import sys, time, argparse
import gym
import numpy as np
from tqdm import tqdm
from lib.common_utils import TabularUtils
from lib.regEnvs import *



class Tabular_DP:
    def __init__(self, args):
        self.env = args.env # 
        self.gamma = 0.99 # discount factor
        self.theta = 1e-5 # convergence threshold
        self.max_iterations = 1000
        self.nA = self.env.action_space.n # 4
        self.nS = self.env.observation_space.n # 16 or 64

    def compute_q_value_cur_state(self, s, value_func):
        q_s = np.zeros(self.nA)  # Initialize Q-values for all actions in state `s`
        
        for a in range(self.nA):  # Loop through each action
            for prob, next_state, reward, done in self.env.P[s][a]:
                q_s[a] += prob * (reward + self.gamma * value_func[next_state] * (not done))
        
        return q_s


    def value_iteration(self):
        value_func = np.zeros(self.nS)  # Initialize value function
        policy_optimal = np.zeros([self.nS, self.nA])  # Initialize policy (one-hot encoded)
        
        for _ in range(self.max_iterations):  # Loop until convergence or max_iterations
            delta = 0  # Change in value function
            
            for s in range(self.nS):  # Loop through all states
                v_prev = value_func[s]
                q_s = self.compute_q_value_cur_state(s, value_func)
                value_func[s] = np.max(q_s)  # Update value function for state `s`
                delta = max(delta, abs(v_prev - value_func[s]))
            
            if delta < self.theta:  # Convergence check
                break

        # Derive optimal policy from the value function
        for s in range(self.nS):
            q_s = self.compute_q_value_cur_state(s, value_func)
            optimal_action = np.argmax(q_s)
            policy_optimal[s, optimal_action] = 1  # One-hot encode the optimal action
        
        return value_func, policy_optimal




class Tabular_TD:
    def __init__(self, args):
        self.env = args.env
        self.num_episodes=10000
        self.gamma = 0.99
        self.alpha = 0.05
        self.env_nA = self.env.action_space.n
        self.env_nS = self.env.observation_space.n
        self.tabularUtils = TabularUtils(self.env)
    

    def sarsa(self, epsilon):
        Q = np.zeros((self.env_nS, self.env_nA))  # Initialize Q-values
        alpha = self.alpha  # Learning rate
        gamma = self.gamma  # Discount factor

        for episode in range(self.num_episodes):
            state = self.env.reset()  # Initialize state
            done = False
            # Select an action using epsilon-greedy policy
            action = self.epsilon_greedy(Q, state, epsilon)

            while not done:
                # Take action, observe reward and next state
                next_state, reward, done, _ = self.env.step(action)
                # Select next action using epsilon-greedy policy
                next_action = self.epsilon_greedy(Q, next_state, epsilon)
                # Update Q-value for the current state-action pair
                Q[state, action] += alpha * (
                    reward + gamma * Q[next_state, next_action] - Q[state, action]
                )
                # Transition to the next state and action
                state, action = next_state, next_action

        # Derive policy from Q-values
        sarsa_policy = self.q_values_to_policy(Q)
        return Q, sarsa_policy

    def epsilon_greedy(self, Q, state, epsilon):
        """
        Select an action using the epsilon-greedy policy.
        """
        if np.random.rand() < epsilon:
            return np.random.randint(self.env_nA)  # Random action (exploration)
        return np.argmax(Q[state])  # Greedy action (exploitation)

    def q_values_to_policy(self, Q):
        """
        Convert Q-values to a one-hot encoded policy.
        """
        policy = np.zeros((self.env_nS, self.env_nA))
        for state in range(self.env_nS):
            optimal_action = np.argmax(Q[state])
            policy[state, optimal_action] = 1
        return policy


def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument('--map_size', dest='map_size', type=int, default=4,  # Default map size is 4x4
                        choices=[4, 8], help="Specify the map size: 4 or 8.")
    return parser.parse_args()

## convert back to readable policy
def render_policy_readable(policy):
    """
    Render a one-hot encoded policy in a human-readable format with directions.
    
    Args:
        policy (ndarray): One-hot encoded policy array of shape (nS, nA).

    Returns:
        List of strings: Human-readable policy with actions for each state.
    """
    action_map = {0: "Left", 1: "Down", 2: "Right", 3: "Up"}
    readable_policy = []

    for state, actions in enumerate(policy):
        optimal_action = np.argmax(actions)  # Find the index of the optimal action
        readable_policy.append(f"State {state}: {action_map[optimal_action]}")

    return readable_policy


if __name__ == "__main__":
    args = parse_arguments()
    if args.map_size == 4:
        args.env_name = "FrozenLake-Deterministic-v1"
    elif args.map_size == 8:
        args.env_name = "FrozenLake-Deterministic-8x8-v1"
    # args.env = gym.make(args.env_name)
    # tabularUtils = TabularUtils(args.env)
    
    # # example dummy policies
    # if args.map_size == 4:
    #     dummy_policy = np.array([1, 2, 2, 1, 1, 0, 3, 1, 2, 1, 3, 1, 2, 2, 3, 0])
    # elif args.map_size == 8:
    #     dummy_policy = np.array([2, 2, 2, 2, 2, 2, 2, 1,
    #                              0, 0, 0, 0, 0, 0, 0, 1,
    #                              0, 0, 0, 0, 0, 0, 0, 1,
    #                              0, 0, 0, 0, 0, 0, 0, 1,
    #                              0, 0, 0, 0, 0, 0, 0, 0,
    #                              0, 0, 0, 0, 0, 0, 0, 0,
    #                              0, 0, 0, 0, 0, 0, 0, 0,
    #                              0, 0, 0, 0, 0, 0, 0, 0])
    # one_not_dummy_policy = tabularUtils.deterministic_policy_to_onehot_policy(dummy_policy)    
    # # render
    # tabularUtils.render(one_not_dummy_policy)

    # # test value iteration
    # dp = Tabular_DP(args)
    
    # # Compute value iteration results
    # V_optimal, policy_optimal = dp.value_iteration()
    # print("Optimal Value Function:", V_optimal)
    # print("Optimal Policy (one-hot):", policy_optimal)
    
    
    # # test SARSA
    # # td = Tabular_TD(args)

    # # render a video
    # tabularUtils.render(policy_optimal) # from Tabular_DP
    # # tabularUtils.render(policy_sarsa) # from Tabular_TD
    
    ##########################################################
    # python VI_SARSA.py --map_size 8
    args.env = gym.make(args.env_name)
    dp = Tabular_DP(args)

    # Compute value iteration results
    V_optimal, policy_optimal = dp.value_iteration()
    print("Optimal Value Function:", V_optimal)
    print("Optimal Policy (one-hot):", policy_optimal)
    
    # Create an instance of TabularUtils
    tabularUtils = TabularUtils(args.env)
    optimal_policy_01 = tabularUtils.onehot_policy_to_deterministic_policy(policy_optimal)
    print("Policy with ε=0.01:", optimal_policy_01)

    # Render the policy
    tabularUtils = TabularUtils(args.env)
    tabularUtils.render(policy_optimal)
    
    # (a) For 4 × 4 Grid: Run the script with --map_size 4. Report the optimal value function and policy.
    # (b) For 8 × 8 Grid: Run the script with --map_size 8. Similarly, report the results.
    ##########################################################
    # args.env = gym.make(args.env_name)
    # td = Tabular_TD(args)
    # td.alpha = 0.05  # Learning rate
    # td.num_episodes = 10000  # Number of episodes
    # # Test SARSA for ε = 0.01
    # td.alpha = 0.05  # Learning rate
    # Q_01, policy_sarsa_01 = td.sarsa(0.01)  # Compute SARSA with ε=0.01
    # print("Policy with ε=0.01:", policy_sarsa_01)
    # tabularUtils = TabularUtils(args.env)
    # tabularUtils.render(policy_sarsa_01)

    # # Test SARSA for ε = 0.2
    # td.alpha = 0.05  # Learning rate
    # Q_02, policy_sarsa_02 = td.sarsa(0.2)  # Compute SARSA with ε=0.2
    # print("Policy with ε=0.2:", policy_sarsa_02)
    # tabularUtils.render(policy_sarsa_02)
    
    # # Create an instance of TabularUtils
    # tabularUtils = TabularUtils(args.env)
    
    # # Test SARSA for ε = 0.01
    # Q_01, policy_sarsa_01 = td.sarsa(0.01)  # Compute SARSA with ε=0.01
    # deterministic_policy_01 = tabularUtils.onehot_policy_to_deterministic_policy(policy_sarsa_01)
    # print("Policy with ε=0.01:", deterministic_policy_01)
    # tabularUtils.render(policy_sarsa_01)

    # # Test SARSA for ε = 0.2
    # Q_02, policy_sarsa_02 = td.sarsa(0.2)  # Compute SARSA with ε=0.2
    # deterministic_policy_02 = tabularUtils.onehot_policy_to_deterministic_policy(policy_sarsa_02)
    # print("Policy with ε=0.2:", deterministic_policy_02)
    # tabularUtils.render(policy_sarsa_02)


