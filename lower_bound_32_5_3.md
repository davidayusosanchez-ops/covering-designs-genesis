# C(32,5,3) >= 501

The Schönheim bound is 500. Suppose a covering has exactly 500 blocks.

1. Every point is in at least C(31,4,2) = 78 blocks, and the 32 point degrees add up to 2500 = 32*78 + 4. So at most 4 points ("heavy") have degree above 78. The others are "light".
2. Every pair is in at least 10 blocks. Write r_xy = 10 + e_xy. For a triple covered m times, let its excess be m - 1. The excesses of the triples on a pair xy add up to 3 r_xy - 30 = 3 e_xy, a multiple of 3.
3. For a light point x, the e_xy add up to 4*78 - 310 = 2. View the excess of {x,y,z} as the weight of the edge yz. The weighted degrees are multiples of 3 and add up to 6. One vertex of degree 6 is impossible, since an edge has two ends. So there are two vertices of degree 3 joined by one edge of weight 3. Hence every triple with a light point has excess 0 or 3.
4. The total excess is 500*10 - 4960 = 40, which is 1 modulo 3. So the triples made only of heavy points have total excess 1 modulo 3.
5. By 2 and 3, for each heavy pair the excesses of its all-heavy triples add up to 0 modulo 3. With at most two heavy points there are no all-heavy triples. With three, this makes the single triple 0 modulo 3. With four, a, b, c, d, the pairs ab, ac and ad give abc+abd = abc+acd = abd+acd = 0, so 2 abc = 0. Then abd = acd = 0, and the pair bc gives bcd = 0. In every case the total is 0 modulo 3, which contradicts 4.
