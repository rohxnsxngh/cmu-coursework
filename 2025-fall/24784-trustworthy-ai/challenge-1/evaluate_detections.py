#!/usr/bin/env python3
"""
Verification script for CMU 24784 Challenge 1.1 Object Detection Evaluation
"""

import joblib
import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
import os

def box_area(box):
    """ Compute the box area, given all the vertices
    # Arguments
        box:  (4, N) ndarray
    # Returns
        areas: (N, ) ndarray
    """
    # Box format: [x1, y1, x2, y2] where (x1,y1) is top-left, (x2,y2) is bottom-right
    # Area = (x2 - x1) * (y2 - y1)
    areas = (box[:, 2] - box[:, 0]) * (box[:, 3] - box[:, 1])
    return areas

def box_iou(box1, box2):
    '''
      Compute the iou between box1 and box2
      ONLY consider the SINGLE ground truth, which is a simplified case
      box1: (N, 4) ndarray
      box2: (N, 4) ndarray
      return: (N, ) iou scores
    '''
    eps = 1e-7

    # Split boxes into coordinates
    a1, a2 = np.split(box1, 2, axis=1)  # a1: [x1, y1], a2: [x2, y2]
    b1, b2 = np.split(box2, 2, axis=1)  # b1: [x1, y1], b2: [x2, y2]

    # Compute intersection coordinates
    # Top-left corner of intersection: max of top-left corners
    inter_tl = np.maximum(a1, b1)  # [max(x1_a, x1_b), max(y1_a, y1_b)]
    # Bottom-right corner of intersection: min of bottom-right corners
    inter_br = np.minimum(a2, b2)  # [min(x2_a, x2_b), min(y2_a, y2_b)]

    # Intersection area - ensure non-negative by using maximum with 0
    inter_wh = np.maximum(inter_br - inter_tl, 0)  # [width, height]
    inter = inter_wh[:, 0] * inter_wh[:, 1]  # width * height

    # Union area = area1 + area2 - intersection
    area1 = box_area(box1)
    area2 = box_area(box2)
    union = area1 + area2 - inter

    return inter / (union + eps)

def interp_ap(recall, precision, method='interp'):
    """ Compute the average precision, given the recall and precision curves
    # Arguments
        recall:    The recall curve (list)
        precision: The precision curve (list),
        methods: 'continuous', 'interp'
    # Returns
        Average precision, precision curve, recall curve
    """

    # Append sentinel values to beginning and end
    # Recall should start with 0.0 and end with 1.0
    # Precision should start with 1.0 and end with 0.0

    appended_recall = np.concatenate(([0.0], recall, [1.0]))
    appended_prec_input = np.concatenate(([1.0], precision, [0.0]))

    # Compute the precision envelope
    appended_prec = np.flip(np.maximum.accumulate(np.flip(appended_prec_input)))   # get the p(r) = \max_{r<=r'} p(r')

    # Integrate area under curve
    if method == 'interp':
        x = np.linspace(0, 1, 101)  # 101-point interp (COCO)
        ap = np.trapz(np.interp(x, appended_recall, appended_prec), x)      # get the average precision based on the areas under interpolated curves
    else:  # 'continuous'
        i = np.where(appended_recall[1:] != appended_recall[:-1])[0]  # points where x axis (recall) changes
        ap = np.sum((appended_recall[i + 1] - appended_recall[i]) * appended_prec[i + 1])  # area under curve

    return ap, appended_prec_input, appended_prec, appended_recall

def compute_ap(df, num_gt, iou_thres):
    """ Compute the average precision, given the recall and precision curves
    # Arguments
        df:         DataFrame inputs containing predicted classes, iou_scores, and confidence
        num_gt:     The precision curve (list),
        iou_thres:  IoU threshold of True Positive (TP) detection
    # Returns
        Average precision, precision curve, recall curve
    """
    df = df.sort_values('conf_scores', ascending=False).reset_index(drop=True)  # Sort by confidence scores in descending order
    tp_fp = np.arange(1, len(df)+1, 1)
    tp = ((df['iou_scores'] >= iou_thres) & (df['predicted_class'] == 'stopsign')).cumsum().values    # get the true positive sets
    precision = tp / tp_fp      # array (N, )
    recall = tp / num_gt        # array (N, )

    ap, prec_raw, prec, recall = interp_ap(recall, precision)           # get the AP and returned curve for plot

    return ap, prec_raw, prec, recall

def plot_pr_curves(recall, prec_raw, prec, save_path=None):
    """ Visualize the P-R curves
        Visualize the areas under P-R curves
    """
    plt.figure(figsize=(10, 6))
    plt.plot(recall, prec_raw, label='Raw curve', linewidth=2)
    plt.plot(recall, prec, label='Precision Envelope', linewidth=2)
    plt.fill_between(recall, np.zeros_like(recall), prec, color='orange', alpha=0.2, label='Average Precision')
    plt.legend()
    plt.title('P-R Curve')
    plt.xlabel('Recall')
    plt.ylabel('Precision')
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 1)
    plt.ylim(0, 1.05)

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.close()
    else:
        plt.show()

def main():
    # Load the Detection Results from SafeBench_v2
    print("Loading detection results...")
    inputs = joblib.load('results.pkl')
    print("Data keys:", inputs.keys())
    print("Number of ground truth labels:", inputs['num_labels'])

    # Compute IoU scores
    print("\nComputing IoU scores...")
    iou_scores = box_iou(inputs['ground_truth_bbox'], inputs['predicted_bbox'])

    # Build dataframe
    input_dict = {
        'image_id': inputs['image_id'],
        'predicted_class': inputs['predicted_class'],
        'conf_scores': inputs['conf_scores'],
        'iou_scores': iou_scores,
    }
    df = pd.DataFrame.from_dict(input_dict)

    # Filter valid detections
    df = df[df.conf_scores >= 0]

    # Get stop sign detections
    df_stopsign = df.loc[(df.predicted_class=='stopsign')]
    print(f"Number of stop sign detections: {len(df_stopsign)}")

    # Create plots directory
    if not os.path.exists('plots'):
        os.makedirs('plots')

    # Traverse over IoU threshold, get AP@[0.5:0.1:0.9]
    iou_thresholds = np.arange(0.5, 1.0, 0.1)
    ap_results = []
    pr_curves = []

    print("\n=== Object Detection Evaluation Results ===")
    print("IoU Threshold | Average Precision")
    print("-" * 35)

    for i, iou_thres in enumerate(iou_thresholds):
        ap, prec_raw, prec, recall = compute_ap(df_stopsign, inputs['num_labels'], iou_thres)
        ap_results.append(ap)
        pr_curves.append((recall, prec_raw, prec, iou_thres))
        print(f"    {iou_thres:.1f}       |      {ap:.4f}")

        # Save individual P-R curve
        plt.figure(figsize=(10, 6))
        plt.plot(recall, prec_raw, label='Raw curve', linewidth=2)
        plt.plot(recall, prec, label='Precision Envelope', linewidth=2)
        plt.fill_between(recall, np.zeros_like(recall), prec, color='orange', alpha=0.2, label='Average Precision')
        plt.legend()
        plt.title(f'P-R Curve at IoU Threshold = {iou_thres:.1f} (AP = {ap:.4f})')
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.grid(True, alpha=0.3)
        plt.xlim(0, 1)
        plt.ylim(0, 1.05)
        plt.savefig(f'plots/pr_curve_iou_{iou_thres:.1f}.png', dpi=300, bbox_inches='tight')
        plt.close()

    # Create summary table
    results_df = pd.DataFrame({
        'IoU Threshold': iou_thresholds,
        'Average Precision (AP)': ap_results
    })

    print(f"\n=== Average Precision Results Summary ===")
    print(results_df.to_string(index=False, float_format='%.4f'))
    print()

    # Plot AP vs IoU threshold
    plt.figure(figsize=(10, 6))
    plt.plot(iou_thresholds, ap_results, 'o-', linewidth=2, markersize=8, color='darkblue')
    plt.xlabel('IoU Threshold')
    plt.ylabel('Average Precision (AP)')
    plt.title('Average Precision vs IoU Threshold\n(Stop Sign Detection)')
    plt.grid(True, alpha=0.3)
    plt.xticks(iou_thresholds)
    for i, (x, y) in enumerate(zip(iou_thresholds, ap_results)):
        plt.annotate(f'{y:.3f}', (x, y), textcoords="offset points", xytext=(0,10), ha='center')
    plt.savefig('plots/ap_vs_iou_threshold.png', dpi=300, bbox_inches='tight')
    plt.close()

    # Plot all P-R curves in a single figure
    plt.figure(figsize=(12, 8))
    colors = ['red', 'blue', 'green', 'purple', 'orange']

    for i, (recall, prec_raw, prec, iou_thres) in enumerate(pr_curves):
        plt.plot(recall, prec, label=f'IoU@{iou_thres:.1f} (AP={ap_results[i]:.3f})',
                 color=colors[i], linewidth=2)
        # Fill area under curve for the first one to show AP concept
        if i == 0:
            plt.fill_between(recall, np.zeros_like(recall), prec,
                            color=colors[i], alpha=0.2)

    plt.xlabel('Recall')
    plt.ylabel('Precision')
    plt.title('Precision-Recall Curves at Different IoU Thresholds\n(Stop Sign Detection)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 1)
    plt.ylim(0, 1.05)
    plt.savefig('plots/all_pr_curves.png', dpi=300, bbox_inches='tight')
    plt.close()

    print(f"=== Analysis and Observations ===")
    print(f"• Highest AP: {max(ap_results):.4f} at IoU threshold {iou_thresholds[np.argmax(ap_results)]:.1f}")
    print(f"• Lowest AP: {min(ap_results):.4f} at IoU threshold {iou_thresholds[np.argmin(ap_results)]:.1f}")
    print(f"• AP Range: {max(ap_results) - min(ap_results):.4f}")
    print(f"• Mean AP: {np.mean(ap_results):.4f}")

    # Verification against expected range
    print(f"\n=== Verification ===")
    mean_ap = np.mean(ap_results)
    if 0.3 <= mean_ap <= 0.5:
        print(f"✓ PASS: Mean AP ({mean_ap:.4f}) is within expected range [0.3, 0.5]")
    else:
        print(f"✗ FAIL: Mean AP ({mean_ap:.4f}) is outside expected range [0.3, 0.5]")

    # Save results for report
    return {
        'ap_results': ap_results,
        'iou_thresholds': iou_thresholds,
        'results_df': results_df,
        'num_gt': inputs['num_labels'],
        'num_stopsign_detections': len(df_stopsign)
    }

if __name__ == "__main__":
    results = main()