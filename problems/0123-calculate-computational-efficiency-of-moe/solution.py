def compute_efficiency(n_experts, k_active, d_in, d_out):
    dense_layer = n_experts * d_in * d_out
    moe = k_active * d_in * d_out

    return (dense_layer - moe) / dense_layer * 100
