import Overlap

/-! Score transfer on one affine cell, in terms of its two unnormalized laws.
The score z is divided by the chosen cutoff. The trigger r is its reciprocal. -/
noncomputable section
namespace AffineUnion
variable {X : Type}

def scored (r : ℝ) (z : X → ℝ) (k : ℕ) (x : X) := T (1+r-2*z x) k

lemma large_value {r y : ℝ} (hr : 0 < r) (hr' : r ≤ 1) (hy : 1 ≤ y) (k : ℕ) :
    |T (1+r-2*y) k| ≤ (9*y)^k := by
  have hs : |1+r-2*y| ≤ 4*y := abs_le.mpr ⟨by linarith,by linarith⟩
  have nn : 0 < y := by linarith
  induction k using Nat.twoStepInduction with
  | zero => simp [T]
  | one => rw [T,pow_one]; linarith
  | more j h0 h1 =>
    rw [T]
    apply (abs_sub _ _).trans
    rw [abs_mul,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    have t := mul_le_mul (mul_le_mul_of_nonneg_left hs (by norm_num : (0:ℝ) ≤ 2))
      h1 (abs_nonneg _) (by positivity)
    have u : (9*y)^j ≤ y^2*(9*y)^j :=
      le_mul_of_one_le_left (by positivity) (by nlinarith)
    rw [pow_succ] at t
    rw [pow_succ,pow_succ]
    linarith only [t,u,h0,show 0 ≤ y^2*(9*y)^j by positivity]

lemma pointwise {r y a : ℝ} (hr : 0 < r) (hr' : r ≤ 1)
    (binary : y = 0 ∧ a = 0 ∨ r ≤ y ∧ a = 1) (k : ℕ) :
    |T (1+r-2*y) k - T (1+r) k * (1-a)| ≤ 1 + 9^k * y^k := by
  rcases binary with ⟨rfl,rfl⟩|⟨hy,rfl⟩
  · simp only [mul_zero,sub_zero,mul_one,sub_self,abs_zero]
    positivity
  rw [sub_self,mul_zero,sub_zero]
  rcases lt_or_ge y 1 with h|h
  · have nn := hr.trans_le hy
    exact (oscillation (by linarith : -1 < 1+r-2*y) (by linarith) k).trans
      (le_add_of_nonneg_right (by positivity))
  · rw [← mul_pow]
    exact (large_value hr hr' h k).trans (le_add_of_nonneg_left (by norm_num))

variable (L : (X → ℝ) →ₗ[ℝ] ℝ)

lemma score_price {A δ r : ℝ} (ha : 1 ≤ A) (hd : 0 ≤ δ) (hr : 0 < r)
    (hr' : r ≤ 1) (z : X → ℝ) (k : ℕ)
    (low : ∀ i ≤ k, |L (z^i)| ≤ A^i * δ) :
    |L (scored r z k)| ≤ (9*A)^k * δ := by
  have na : 0 < A := by linarith
  have aux (j i : ℕ) (fit : i + j ≤ k) :
      |L (z^i * scored r z j)| ≤ A^i * ((9*A)^j * δ) := by
    induction j using Nat.twoStepInduction generalizing i with
    | zero =>
      have eq : scored r z 0 = 1 := by funext x; rfl
      rw [eq,mul_one,pow_zero,one_mul]
      exact low i (by omega)
    | one =>
      have eq : z^i * scored r z 1 = (1+r) • z^i - (2:ℝ) • z^(i+1) := by
        funext x
        simp only [scored,T,Pi.mul_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,pow_succ]
        ring
      rw [eq,map_sub,L.map_smul,L.map_smul,smul_eq_mul,smul_eq_mul]
      apply (abs_sub _ _).trans
      rw [abs_mul,abs_mul,abs_of_pos (by positivity : 0 < 1+r),
        abs_of_pos (by norm_num : (0:ℝ)<2),pow_one]
      have a := mul_le_mul (show 1+r ≤ 2*A by linarith) (low i (by omega))
        (abs_nonneg _) (by positivity)
      have b := low (i+1) fit
      rw [pow_succ A] at b
      linarith only [a,b, show 0 ≤ A^i*A*δ by positivity]
    | more j h0 h1 =>
      have eq : z^i * scored r z (j+2) =
          (2*(1+r)) • (z^i * scored r z (j+1)) -
          (4:ℝ) • (z^(i+1) * scored r z (j+1)) - z^i * scored r z j := by
        funext x
        simp only [scored,T,Pi.mul_apply,Pi.sub_apply,Pi.smul_apply,smul_eq_mul,pow_succ]
        ring
      rw [eq,map_sub,map_sub,L.map_smul,L.map_smul,smul_eq_mul,smul_eq_mul]
      apply (abs_sub _ _).trans
      apply (add_le_add (abs_sub _ _) (h0 i (by omega))).trans
      rw [abs_mul,abs_of_pos (by positivity : 0 < 2*(1+r)),abs_mul,
        abs_of_pos (by norm_num : (0:ℝ)<4)]
      have a := mul_le_mul (show 2*(1+r) ≤ 4*A by linarith) (h1 i (by omega))
        (abs_nonneg _) (by positivity)
      have b := h1 (i+1) (by omega)
      have u := mul_le_mul_of_nonneg_right (show 1 ≤ 9*A^2 by nlinarith)
        (show 0 ≤ A^i * ((9*A)^j * δ) by positivity)
      rw [pow_succ] at a
      rw [pow_succ A,pow_succ (9*A)] at b
      rw [pow_succ (9*A),pow_succ (9*A)]
      linarith only [a,b,u]
  simpa only [pow_zero,one_mul] using aux k 0 (by simp)

def Positive (P : (X → ℝ) →ₗ[ℝ] ℝ) := ∀ f g, (∀ x, f x ≤ g x) → P f ≤ P g

lemma expect_error {P : (X → ℝ) →ₗ[ℝ] ℝ} (hp : Positive P)
    {f g : X → ℝ} (h : ∀ x, |f x| ≤ g x) : |P f| ≤ P g := by
  have a : P (-g) ≤ P f := hp _ _ fun x => (abs_le.mp (h x)).1
  rw [map_neg] at a
  exact abs_le.mpr ⟨a,hp _ _ fun x => (abs_le.mp (h x)).2⟩

set_option maxHeartbeats 450000 in
theorem score_transfer {P Q : (X → ℝ) →ₗ[ℝ] ℝ}
    (hp : Positive P) (hq : Positive Q)
    {A δ r : ℝ} (ha : 1 ≤ A) (hd : 0 ≤ δ) (hr : 0 < r) (hr' : r ≤ 1)
    (z a : X → ℝ) (binary : ∀ x, z x = 0 ∧ a x = 0 ∨ r ≤ z x ∧ a x = 1)
    (k : ℕ) (low : ∀ i ≤ k, |(P-Q) (z^i)| ≤ A^i * δ) :
    T (1+r) k * |P a - Q a| ≤
      2 * Q 1 + 2 * 9^k * Q (z^k) + δ * (T (1+r) k + 1 + 2*(9*A)^k) := by
  let R := T (1+r) k
  let f := scored r z k - R • (1-a)
  let g := (1 : X → ℝ) + ((9:ℝ)^k) • z^k
  have pos : 0 ≤ R := le_trans (by positivity) (growth hr.le k).1
  have pt (x : X) : |f x| ≤ g x := by
    simpa only [f,g,R,scored,Pi.sub_apply,Pi.add_apply,Pi.smul_apply,smul_eq_mul,
      Pi.one_apply,Pi.pow_apply] using pointwise hr hr' (binary x) k
  have h1 := expect_error hp pt
  have h2 := expect_error hq pt
  have h3 := score_price (P-Q) ha hd hr hr' z k low
  have c0 : |P 1 - Q 1| ≤ δ := by
    simpa only [pow_zero,one_mul,LinearMap.sub_apply] using low 0 (Nat.zero_le k)
  have ck : |P (z^k) - Q (z^k)| ≤ A^k * δ := low k le_rfl
  have bu := mul_le_mul_of_nonneg_left (abs_le.mp ck).2
    (show 0 ≤ (9:ℝ)^k by positivity)
  have bc := (abs_le.mp c0).2
  have e : R * (P a - Q a) = (P f - Q f) - (P-Q) (scored r z k) + R*(P 1-Q 1) := by
    simp only [f,map_sub,LinearMap.sub_apply,LinearMap.map_smul,smul_eq_mul]
    ring
  change R * |P a - Q a| ≤ _
  rw [← abs_of_nonneg pos, ← abs_mul,e]
  apply (abs_add_le ..).trans
  apply (add_le_add (abs_sub _ _) (le_refl _)).trans
  apply (add_le_add (add_le_add ((abs_sub _ _).trans (add_le_add h1 h2)) h3)
    (le_refl _)).trans
  rw [abs_mul,abs_of_nonneg pos]
  have upper := mul_le_mul_of_nonneg_left c0 pos
  simp only [g,map_add,LinearMap.map_smul,smul_eq_mul,mul_pow]
  unfold R at upper
  linarith only [upper,bu,bc]

end AffineUnion

#print axioms AffineUnion.score_price
#print axioms AffineUnion.score_transfer
