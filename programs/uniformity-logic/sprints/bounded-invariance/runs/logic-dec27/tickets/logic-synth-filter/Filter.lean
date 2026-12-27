import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace LogarithmicCut

/-- The sharper upper line on dyadic tree sizes, after clearing 2^t. -/
theorem forest_line (u t : ℕ) :
    (u+2)*2^t ≤ t*2^t + 2*2^u := by
  by_cases small : u+2 ≤ t
  · exact (Nat.mul_le_mul_right _ small).trans (Nat.le_add_right _ _)
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (show t ≤ u+1 by omega)
  have growth : j+1 ≤ 2^j := Nat.lt_two_pow_self
  rw [show 2*2^u = (2:ℕ)^t * 2^j by
        rw [← pow_add, ← hj, pow_succ, Nat.mul_comm],
      show u+2 = t+(j+1) by omega, add_mul]
  exact Nat.add_le_add_left (by rw [Nat.mul_comm]; exact Nat.mul_le_mul_left _ growth) _

/-- Vote accounting on disjoint sites. Z counts vertices removed, q clean
roots, y good roots, a good terminals, r residual time sites. -/
theorem required {C R L n b m d a r y q Z : ℝ}
    (rc : 24 ≤ R) (cc : 12*(R+4) ≤ C) (ll : 2 ≤ L)
    (dd : 0 ≤ d) (sites : C*m-Z ≤ n)
    (votes : 2*R*b ≤ R*(C*m-Z) - R*(C-R)*d - 2*C*a + 2*R*y)
    (passes : L*(n-2*b) ≤ 2*n)
    (roots : y ≤ q+2*d) (ends : r ≤ a+d) :
    C*(L*r + R*L*d/3) + R*(Z-L*q) ≤ C*(R*m) := by
  have lp : 0 ≤ L := by linarith
  have rp : 0 ≤ R := by linarith
  have cp : 0 ≤ C := by linarith
  have h1 := mul_le_mul_of_nonneg_left sites (mul_nonneg rp (sub_nonneg.mpr ll))
  have h2 := mul_le_mul_of_nonneg_left votes lp
  have h3 := mul_le_mul_of_nonneg_left passes rp
  have h4 := mul_le_mul_of_nonneg_left roots (mul_nonneg rp lp)
  have h5 := mul_le_mul_of_nonneg_left ends (mul_nonneg cp lp)
  have h6 := mul_le_mul_of_nonneg_right cc (show 0 ≤ R*L*d by positivity)
  have h7 := mul_le_mul_of_nonneg_right rc (show 0 ≤ C*L*d by positivity)
  linarith only [h1,h2,h3,h4,h5,h6,h7,show 0 ≤ C*R*L*d by positivity]

/-- Combine either site bound with the lower bound. For the ordinary
bound u = p-L. For the sharper one u = p-L+psi. -/
theorem compare_sites {C R L m d r Z q K u : ℝ}
    (cp : 0 < C) (lp : 0 < L) (dp : 0 ≤ d) (k : 12*K ≤ R)
    (lo : C*(L*r + R*L*d/3) + R*(Z-L*q) ≤ C*(R*m))
    (hi : R*m ≤ r*(L+u)+K*L*d) :
    C*R*L*d/4 + R*(Z-L*q) ≤ C*r*u := by
  have e := mul_le_mul_of_nonneg_right k (show 0 ≤ C*L*d by positivity)
  linarith only [e, lo, mul_le_mul_of_nonneg_left hi cp.le]

theorem excess {C R L m r Z q e g : ℝ}
    (cp : 0 < C) (rp : 0 < R) (lp : 0 < L) (gp : 0 ≤ g)
    (left : L*r ≤ R*m) (right : R*(Z-L*q) ≤ C*r*g)
    (logs : C*m*g ≤ 4*e) :
    L*(Z-L*q) ≤ 4*e := by
  apply le_of_mul_le_mul_left _ rp
  linarith only [mul_le_mul_of_nonneg_left left (mul_nonneg cp.le gp),
    mul_le_mul_of_nonneg_left right lp.le, mul_le_mul_of_nonneg_left logs rp.le]

/-- A passing graph would permit only a tiny excess of log(Cm) over L. -/
theorem tight {C L H m q S Z e g : ℝ}
    (cc : 512 ≤ C) (ll : 500 ≤ L) (lh : L ≤ H)
    (mp : 0 < m) (qp : 0 ≤ q)
    (sh : H^2 ≤ S) (price : S*q ≤ m)
    (tree : H*q ≤ Z) (strict : e < Z)
    (ex : L*(Z-L*q) ≤ 4*e) (logs : C*m*g ≤ 4*e) :
    H < L+5 ∧ 64*H*g < 1 := by
  have hp : 0 < H := by linarith
  have cp : 0 < C := by linarith
  have lt : Z < (L+5)*q := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ L-4 by linarith)
    linarith only [strict,ex,
      mul_le_mul_of_nonneg_right (show 20 ≤ L by linarith) qp]
  have near : H < L+5 := by
    by_contra! bad
    linarith only [tree,lt,mul_le_mul_of_nonneg_right bad qp]
  have zq : Z < 2*H*q := by
    linarith only [lt,mul_le_mul_of_nonneg_right (show L+5 ≤ 2*H by linarith) qp]
  have hq : H^2*q ≤ m := (mul_le_mul_of_nonneg_right sh qp).trans price
  have hz : H*Z < 2*m := by
    linarith only [hq,mul_lt_mul_of_pos_left zq hp]
  refine ⟨near, ?_⟩
  apply lt_of_mul_lt_mul_left _ (mul_nonneg cp.le mp.le)
  linarith only [hz, mul_lt_mul_of_pos_left strict hp,
    mul_le_mul_of_nonneg_left logs hp.le, mul_le_mul_of_nonneg_right cc mp.le]

theorem log_line {w : ℝ} (lo : 99/100 ≤ w) (hi : w ≤ 1) :
    (5/3)*(w-1) ≤ Real.log w / Real.log 2 := by
  have wp : 0 < w := by linarith
  have ln : 2/3 ≤ Real.log 2 := by linarith [Real.log_two_gt_d9]
  apply (le_div_iff₀ (show 0 < Real.log 2 by linarith)).2
  have ll := mul_le_mul_of_nonneg_left ln (sub_nonneg.mpr hi)
  have h : (10/9)*(w-1) ≤ 1 - w⁻¹ := by
    apply le_of_mul_le_mul_left _ wp
    rw [mul_sub w 1, mul_one, mul_inv_cancel₀ wp.ne']
    nlinarith [mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ w-9/10 by linarith)]
  linarith only [ll,h,Real.one_sub_inv_le_log_of_pos wp]

/-- An integer denominator strictly below H must be at most H-1.
The sharper site bound (line) excludes it. -/
theorem same_bits {H L w g : ℝ}
    (ll : 500 ≤ L) (whole : L = H ∨ L+1 ≤ H)
    (near : H < L+5) (thin : 64*H*g < 1)
    (lo : L ≤ H*w) (hi : H*w ≤ L+2*g)
    (line : 0 ≤ g+2*(w-1)-Real.log w / Real.log 2) : L = H := by
  rcases whole with h|h
  · exact h
  have hp : 0 < H := by linarith
  have tiny : g ≤ 1/4 := by
    apply le_of_mul_le_mul_left _ hp
    linarith
  have w0 : 99/100 ≤ w := by
    apply le_of_mul_le_mul_left _ hp
    linarith
  have w1 : w ≤ 1 := by
    apply le_of_mul_le_mul_left _ hp
    linarith
  have gap : 0 ≤ g + (w-1)/3 := by linarith only [line, log_line w0 w1]
  exfalso
  linarith only [mul_nonneg hp.le gap, thin, hi, tiny, h]

/-- Floor remainder and excess sites on the last denominator.
The inputs are real casts. The packing floor supplies upper, and
strict price increase on integer sites supplies used. -/
theorem last_cut {C H q Y S m M Z e : ℝ}
    (cp : 0 < C) (hh : 8 ≤ H) (sh : 2*H ≤ C*S) (ep : 0 ≤ e)
    (many : S ≤ Y) (upper : M < (Y+1)*S) (used : q*(S+1) ≤ m)
    (size : e = C*(m-M)) (cut : e+H*Y ≤ Z)
    (ex : H*(Z-H*q) ≤ 4*e) : False := by
  have hp : 0 < H := by linarith
  have d : Z-H*q ≤ e/2 := by
    apply le_of_mul_le_mul_left _ hp
    linarith only [ex, mul_le_mul_of_nonneg_right hh ep]
  have low : Y ≤ q := by
    apply le_of_mul_le_mul_left _ hp
    linarith
  have high : M+(q-Y)*S < m := by linarith only [many, low, upper, used]
  linarith only [d, size, cut, mul_lt_mul_of_pos_left high cp,
    mul_le_mul_of_nonneg_right sh (sub_nonneg.mpr low)]

#print axioms forest_line
#print axioms required
#print axioms compare_sites
#print axioms excess
#print axioms tight
#print axioms log_line
#print axioms same_bits
#print axioms last_cut

end LogarithmicCut

namespace LogarithmicCut

theorem log_excess {U F g : ℝ} (up : 0 < U) (fp : 0 < F)
    (bounds : U ≤ 2*F) (defg : g = Real.log (U/F) / Real.log 2)
    (ng : 0 ≤ g) : 0 ≤ U-F ∧ U*g ≤ 4*(U-F) := by
  have ln : 1/2 ≤ Real.log 2 := by linarith [Real.log_two_gt_d9]
  have eq : g * Real.log 2 = Real.log (U/F) :=
    (eq_div_iff (show Real.log 2 ≠ 0 by linarith)).mp defg
  have h := Real.log_le_sub_one_of_pos (div_pos up fp)
  have h' := mul_le_mul_of_nonneg_right ln ng
  have fg : F*g ≤ 2*(U-F) := by
    have t : g/2+1 ≤ U/F := by linarith only [h,h',eq]
    have a := (le_div_iff₀ fp).mp t
    linarith only [a]
  constructor
  · linarith only [fg, mul_nonneg fp.le ng]
  · linarith only [fg, mul_le_mul_of_nonneg_right bounds ng]

/-- End-to-end numerical contradiction for a passing graph with only late
clean histories. Counts and bit lengths are cast to reals. F is 2^L, g is
p-L. Inputs retain the two site estimates, graph counts, price and scale
identities. No positivity of r or q is assumed. -/
theorem no_late {C R K m M n b Z y q a r d L H F S Y g w : ℝ}
    (cc : 512 ≤ C) (rc : 24 ≤ R) (cost : 12*(R+4) ≤ C)
    (kc : 12*K ≤ R) (ll : 500 ≤ L) (whole : L = H ∨ L+1 ≤ H)
    (mp : 0 < m) (dp : 0 ≤ d) (rn : 0 ≤ r) (qp : 0 ≤ q)
    (sites : C*m-Z ≤ n) (half : C*m ≤ 2*n)
    (votes : 2*R*b ≤ R*(C*m-Z) - R*(C-R)*d - 2*C*a + 2*R*y)
    (passes : L*(n-2*b) ≤ 2*n)
    (roots : y ≤ q+2*d) (ends : r ≤ a+d)
    (small : n < F) (defg : g = Real.log (C*m/F) / Real.log 2)
    (base : R*m ≤ r*(L+g)+K*L*d)
    (coord : 0 < r → R*m = r*(H*w))
    (sharp : 0 < r → R*m ≤ r*(L+(g+2*(w-1)-Real.log w / Real.log 2))+K*L*d)
    (tree : H*q ≤ Z) (used : q*(S+1) ≤ m)
    (sh : H^2 ≤ S) (many : S ≤ Y) (floor : M < (Y+1)*S)
    (same : L = H → F = C*M) (asked : n ≤ C*M-H*Y) : False := by
  have cp : 0 < C := by linarith
  have rp : 0 < R := by linarith
  have lp : 0 < L := by linarith
  have lh : L ≤ H := by rcases whole with h|h <;> linarith
  have dn : 0 ≤ Z-L*q := by linarith only [tree, mul_le_mul_of_nonneg_right lh qp]
  have lo := required rc cost (by linarith : 2 ≤ L) dp sites votes passes roots ends
  have ag := compare_sites cp lp dp kc lo base
  have paid := mul_nonneg rp.le dn
  have damage : 0 ≤ C*R*L*d := by positivity
  have pos : 0 < r := by
    rcases rn.eq_or_lt with rr|rr
    · subst r
      have h : K*L*d ≤ R*L*d/12 := by
        linarith only [mul_le_mul_of_nonneg_right kc (mul_nonneg lp.le dp)]
      have h1 := mul_le_mul_of_nonneg_left h cp.le
      have h2 := mul_le_mul_of_nonneg_left base cp.le
      exfalso
      linarith only [h1,h2,lo,paid,damage,mul_pos cp (mul_pos rp mp)]
    · exact rr
  have gp : 0 ≤ g := by
    apply le_of_mul_le_mul_left _ (mul_pos cp pos)
    linarith only [ag,paid,damage]
  have left : L*r ≤ R*m := by
    apply le_of_mul_le_mul_left _ cp
    linarith only [lo, paid, damage]
  have right : R*(Z-L*q) ≤ C*r*g := by linarith only [ag,damage]
  have bound : R*m ≤ r*(L+2*g) := by
    have er := mul_le_mul_of_nonneg_right kc (show 0 ≤ C*L*d by positivity)
    apply le_of_mul_le_mul_left _ cp
    linarith only [mul_le_mul_of_nonneg_left base cp.le,ag,er,damage,paid]
  obtain ⟨ep,logs⟩ := log_excess (mul_pos cp mp)
    (by linarith only [mul_pos cp mp,half,small] : 0 < F) (by linarith) defg gp
  have ex := excess cp rp lp gp left right logs
  have price : S*q ≤ m := by linarith only [used,qp]
  obtain ⟨near,thin⟩ := tight cc ll lh mp qp sh price tree (by linarith) ex logs
  have matchBits : L = H := by
    apply same_bits ll whole near thin (w := w)
    · apply le_of_mul_le_mul_left _ pos
      linarith only [left,coord pos]
    · apply le_of_mul_le_mul_left _ pos
      linarith only [bound,coord pos]
    · apply le_of_mul_le_mul_left _ (mul_pos cp pos)
      linarith only [compare_sites cp lp dp kc lo (sharp pos), paid, damage]
  subst L
  have power := same rfl
  have two : 2*H ≤ C*S := by
    have big : H ≤ S := by nlinarith
    linarith only [big,ll,mul_le_mul_of_nonneg_right cc (show 0 ≤ S by linarith)]
  exact last_cut cp (by linarith : 8 ≤ H) two ep many floor used
    (by linarith only [power]) (by linarith only [power,asked,sites]) ex

#print axioms log_excess
#print axioms no_late
end LogarithmicCut
