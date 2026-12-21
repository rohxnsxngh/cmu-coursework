import numpy as np
from mytorch.nn.activation import *


class GRUCell(object):
    """GRU Cell class."""

    def __init__(self, input_size, hidden_size):
        self.d = input_size
        self.h = hidden_size
        h = self.h
        d = self.d
        self.x_t = 0

        self.Wrx = np.random.randn(h, d)
        self.Wzx = np.random.randn(h, d)
        self.Wnx = np.random.randn(h, d)

        self.Wrh = np.random.randn(h, h)
        self.Wzh = np.random.randn(h, h)
        self.Wnh = np.random.randn(h, h)

        self.brx = np.random.randn(h)
        self.bzx = np.random.randn(h)
        self.bnx = np.random.randn(h)

        self.brh = np.random.randn(h)
        self.bzh = np.random.randn(h)
        self.bnh = np.random.randn(h)

        self.dWrx = np.zeros((h, d))
        self.dWzx = np.zeros((h, d))
        self.dWnx = np.zeros((h, d))

        self.dWrh = np.zeros((h, h))
        self.dWzh = np.zeros((h, h))
        self.dWnh = np.zeros((h, h))

        self.dbrx = np.zeros((h))
        self.dbzx = np.zeros((h))
        self.dbnx = np.zeros((h))

        self.dbrh = np.zeros((h))
        self.dbzh = np.zeros((h))
        self.dbnh = np.zeros((h))

        self.r_act = Sigmoid()
        self.z_act = Sigmoid()
        self.h_act = Tanh()

        # Define other variables to store forward results for backward here

    def init_weights(self, Wrx, Wzx, Wnx, Wrh, Wzh, Wnh, brx, bzx, bnx, brh, bzh, bnh):
        self.Wrx = Wrx
        self.Wzx = Wzx
        self.Wnx = Wnx
        self.Wrh = Wrh
        self.Wzh = Wzh
        self.Wnh = Wnh
        self.brx = brx
        self.bzx = bzx
        self.bnx = bnx
        self.brh = brh
        self.bzh = bzh
        self.bnh = bnh

    def __call__(self, x, h_prev_t):
        return self.forward(x, h_prev_t)

    def forward(self, x, h_prev_t):
        """GRU cell forward.

        Input
        -----
        x: (input_dim)
            observation at current time-step.

        h_prev_t: (hidden_dim)
            hidden-state at previous time-step.

        Returns
        -------
        h_t: (hidden_dim)
            hidden state at current time-step.

        """
        self.x = x
        self.hidden = h_prev_t
        
        # Calculate reset gate
        # rt = σ(Wrx · xt + brx + Wrh · ht−1 + brh)
        reset_gate_input = self.Wrx @ x + self.brx + self.Wrh @ h_prev_t + self.brh
        self.r = self.r_act.forward(reset_gate_input)
        
        # Calculate update gate
        # zt = σ(Wzx · xt + bzx + Wzh · ht−1 + bzh)
        update_gate_input = self.Wzx @ x + self.bzx + self.Wzh @ h_prev_t + self.bzh
        self.z = self.z_act.forward(update_gate_input)
        
        # Calculate candidate hidden state
        # nt = tanh(Wnx · xt + bnx + rt ⊙ (Wnh · ht−1 + bnh))
        candidate_input = self.Wnx @ x + self.bnx + self.r * (self.Wnh @ h_prev_t + self.bnh)
        self.n = self.h_act.forward(candidate_input)
        
        # Calculate new hidden state
        # ht = (1 − zt) ⊙ nt + zt ⊙ ht−1
        h_t = (1 - self.z) * self.n + self.z * h_prev_t
        
        # Store these for backward pass
        self.reset_gate_input = reset_gate_input
        self.update_gate_input = update_gate_input
        self.candidate_input = candidate_input
        
        return h_t

    def backward(self, delta):
        """GRU cell backward.

        This must calculate the gradients wrt the parameters and return the
        derivative wrt the inputs, xt and ht, to the cell.

        Input
        -----
        delta: (hidden_dim)
                summation of derivative wrt loss from next layer at
                the same time-step and derivative wrt loss from same layer at
                next time-step.

        Returns
        -------
        dx: (1, input_dim)
            derivative of the loss wrt the input x.

        dh_prev_t: (1, hidden_dim)
            derivative of the loss wrt the input hidden h.

        """
        # First, let's compute the gradient with respect to h_t
        dh = delta
        
        # For equation h_t = (1 - z_t) ⊙ n_t + z_t ⊙ h_t-1
        # Gradient w.r.t z_t
        dz = dh * (self.hidden - self.n)
        
        # Gradient w.r.t n_t
        dn = dh * (1 - self.z)
        
        # For equation n_t = tanh(Wnx · x_t + bnx + r_t ⊙ (Wnh · h_t-1 + bnh))
        # Gradient w.r.t tanh input
        dn_raw = self.h_act.backward(dn)
        
        # Gradient w.r.t r_t component
        dr_part = dn_raw * (self.Wnh @ self.hidden + self.bnh)
        
        # Gradients w.r.t Wnx, bnx
        self.dWnx = np.outer(dn_raw, self.x)
        self.dbnx = dn_raw
        
        # Gradients w.r.t Wnh, bnh
        self.dWnh = np.outer(dn_raw * self.r, self.hidden)
        # self.dbnh = dn_raw
        self.dbnh = dn_raw * self.r
        
        # 4. For equation z_t = σ(Wzx · x_t + bzx + Wzh · h_t-1 + bzh)
        # Gradient w.r.t sigmoid input for z_t
        dz_raw = self.z_act.backward(dz)
        
        # Gradients w.r.t Wzx, bzx
        self.dWzx = np.outer(dz_raw, self.x)
        self.dbzx = dz_raw
        
        # Gradients w.r.t Wzh, bzh
        self.dWzh = np.outer(dz_raw, self.hidden)
        self.dbzh = dz_raw
        
        # For equation r_t = σ(Wrx · x_t + brx + Wrh · h_t-1 + brh)
        # Gradient w.r.t sigmoid input for r_t
        dr_raw = self.r_act.backward(dr_part)
        
        # Gradients w.r.t Wrx, brx
        self.dWrx = np.outer(dr_raw, self.x)
        self.dbrx = dr_raw
        
        # Gradients w.r.t Wrh, brh
        self.dWrh = np.outer(dr_raw, self.hidden)
        self.dbrh = dr_raw
        
        # Calculate gradients w.r.t inputs (∂L/∂x_t and ∂L/∂h_t-1)
        # Gradient w.r.t x_t (combination of all paths)
        dx = (self.Wrx.T @ dr_raw) + (self.Wzx.T @ dz_raw) + (self.Wnx.T @ dn_raw)
        
        # Gradient w.r.t h_t-1 (combination of all paths plus direct connection via z_t)
        dh_prev_t = (dh * self.z) + (self.Wrh.T @ dr_raw) + (self.Wzh.T @ dz_raw) + (self.Wnh.T @ (dn_raw * self.r))
        
        return dx, dh_prev_t
