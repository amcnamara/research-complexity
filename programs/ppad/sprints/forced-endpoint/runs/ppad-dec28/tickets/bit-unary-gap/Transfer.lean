import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace AgreementCost
open Finset

/-- On complementary suffix pairs a short representation must have
    a single restriction that works simultaneously for every prefix. -/
theorem diagonal {K Z : Type} [Field K] {t d : ℕ}
    (f : Z → K) (h : Z → Fin d → Fin d → K)
    (u : Fin t → Z → Fin d → K) (v : Fin t → Fin d → K)
    (form : ∀ z a b, h z a b = ∑ j, u j z a * v j b)
    (onOne : ∀ z, f z ≠ 0 → ∀ a, h z a a = f z)
    (onZero : ∀ z, f z = 0 → ∀ a b, b < a → h z a b = 0)
    (short : t < d) : ∃ a, ∀ z, h z a a = f z := by
  classical
  by_contra no
  have bad : ∀ a, ∃ z, h z a a ≠ f z := fun a =>
    not_forall.mp (fun ok => no ⟨a, ok⟩)
  let z a := Classical.choose (bad a)
  have wrong (a) : h (z a) a a ≠ f (z a) := Classical.choose_spec (bad a)
  have van (a) : f (z a) = 0 := by
    by_contra hn
    exact wrong a (onOne (z a) hn a)
  let M : Matrix (Fin d) (Fin d) K := Matrix.of fun a b => h (z a) a b
  have tri : M.BlockTriangular id := by
    intro a b hba
    exact onZero _ (van a) a b hba
  have nz : M.det ≠ 0 := by
    rw [Matrix.det_of_upperTriangular tri]
    apply prod_ne_zero_iff.mpr
    intro a _
    exact (van a) ▸ wrong a
  have unit : IsUnit M := M.isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr nz)
  let A : Matrix (Fin d) (Fin t) K := Matrix.of fun a j => u j (z a) a
  let B : Matrix (Fin t) (Fin d) K := Matrix.of v
  have fac : M = A * B := by
    ext a b
    rw [Matrix.mul_apply]
    exact form _ _ _
  have lower := M.rank_of_isUnit unit
  rw [Fintype.card_fin, fac] at lower
  exact (not_le_of_gt short) (lower ▸ (Matrix.rank_mul_le_left A B).trans A.rank_le_width)

section Coupling
variable {U V : Type} [Fintype U] [Fintype V] {t : ℕ}

noncomputable def test {X : Type} [Fintype X] (w g : X → ℝ) : ℝ := ∑ x, w x * g x

theorem integrate (L : U → ℝ) (R : V → ℝ) (x : Fin t → U → ℝ)
    (y : Fin t → V → ℝ) (c : Fin t → ℝ) (target : ℝ)
    (eq : ∀ a b, L a ≠ 0 → R b ≠ 0 → (∑ j, c j * (x j a * y j b)) = target) :
    ∑ j, c j * (test L (x j) * test R (y j)) = (∑ a, L a) * (∑ b, R b) * target := by
  unfold test
  simp only [Fintype.sum_mul_sum, Finset.sum_mul, Finset.mul_sum]
  conv_lhs => rw [Finset.sum_comm]
  apply sum_congr rfl
  intro b _
  conv_lhs => rw [Finset.sum_comm]
  apply sum_congr rfl
  intro a _
  by_cases ha : L a = 0
  · simp [ha]
  by_cases hb : R b = 0
  · simp [hb]
  rw [← eq a b ha hb, Finset.mul_sum]
  apply sum_congr rfl
  intro j _
  ring

/-- Multiplying two local pairs (p,q) preserves |p| + |q-p| ≤ 1. -/
theorem tensor_step {p q a b : ℝ}
    (x : |p| + |q-p| ≤ 1) (y : |a| + |b-a| ≤ 1) :
    |p*a| + |q*b-p*a| ≤ 1 := by
  have hb : |b| ≤ 1 := by
    calc
      |b| = |a + (b-a)| := by ring_nf
      _ ≤ _ := (abs_add_le _ _).trans y
  calc
    _ = |p| * |a| + |p*(b-a) + (q-p)*b| := by rw [abs_mul]; ring_nf
    _ ≤ |p| * |a| + (|p| * |b-a| + |q-p| * |b|) := by
      rw [← abs_mul p (b-a), ← abs_mul (q-p) b]
      exact add_le_add (le_refl _) (abs_add_le _ _)
    _ = |p| * (|a|+|b-a|) + |q-p| * |b| := by ring
    _ ≤ |p| + |q-p| := add_le_add (mul_le_of_le_one_right (abs_nonneg _) y)
      (mul_le_of_le_one_right (abs_nonneg _) hb)
    _ ≤ 1 := x

/-- u, v are the weights of 01, 10. q is the signed rectangle sum.
    The last inequality controls deletion of BOTH opposite words. -/
structure PairBox (u v q : ℝ) : Prop where
  left : 0 ≤ u ∧ u ≤ 1
  right : 0 ≤ v ∧ v ≤ 1
  signed : |q| ≤ 1
  lower : u + v - 1 ≤ q

theorem rectangle {a b c e : ℝ} (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1)
    (hc : 0 ≤ c ∧ c ≤ 1) (he : 0 ≤ e ∧ e ≤ 1) :
    PairBox (a*e) (b*c) (a*e + b*c - b*e) := by
  have x := mul_nonneg ha.1 he.1
  have y := mul_nonneg hb.1 hc.1
  have m := mul_le_of_le_one_left he.1 ha.2
  have n := mul_le_of_le_one_right hb.1 hc.2
  have l := mul_le_of_le_one_left he.1 hb.2
  refine ⟨⟨x, m.trans he.2⟩, ⟨y, n.trans hb.2⟩, abs_le.mpr ⟨?_, ?_⟩, ?_⟩
  · linarith only [x, y, l, he.2]
  · linarith only [m, n, mul_nonneg (sub_nonneg.mpr hb.2) (sub_nonneg.mpr he.2)]
  · linarith only [l, he.2]

theorem PairBox.mul {u v q x y b : ℝ} (h : PairBox u v q) (k : PairBox x y b) :
    PairBox (u*x) (v*y) (q*b) := by
  have m := mul_le_of_le_one_right h.left.1 k.left.2
  have n := mul_le_of_le_one_right h.right.1 k.right.2
  refine ⟨⟨mul_nonneg h.left.1 k.left.1, m.trans h.left.2⟩,
    ⟨mul_nonneg h.right.1 k.right.1, n.trans h.right.2⟩, ?_, ?_⟩
  · rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) k.signed).trans h.signed
  by_cases hq : q ≤ 0
  · have kb := (le_abs_self b).trans k.signed
    linarith only [m, n, h.lower, mul_le_mul_of_nonpos_left kb hq]
  by_cases hk : x + y - 1 ≤ 0
  · have h1 := (le_abs_self q).trans h.signed
    have l := mul_le_of_le_one_left k.left.1 h.left.2
    have r := mul_le_of_le_one_left k.right.1 h.right.2
    linarith only [l, r, mul_le_mul_of_nonneg_left k.lower (le_of_not_ge hq),
      mul_le_mul_of_nonpos_right h1 hk]
  have pos := mul_le_mul_of_nonneg_left k.lower (le_of_not_ge hq)
  have low := mul_le_mul_of_nonneg_right h.lower (le_of_not_ge hk)
  linarith only [pos, low,
    mul_nonneg (sub_nonneg.mpr h.left.2) (sub_nonneg.mpr k.right.2),
    mul_nonneg (sub_nonneg.mpr h.right.2) (sub_nonneg.mpr k.left.2)]

/-- Prefix after deleting 01...01 and 10...10, and suffix with the
    uniform complementary-pair distribution, for any number of factors. -/
theorem products {I : Type} (s : Finset I) (u v q : I → ℝ)
    (h : ∀ i, PairBox (u i) (v i) (q i)) :
    |(∏ i ∈ s, q i) - (∏ i ∈ s, u i) - (∏ i ∈ s, v i)| ≤ 1 ∧
    |∏ i ∈ s, (u i + v i) / 2| +
    |(∏ i ∈ s, q i) - ∏ i ∈ s, (u i + v i) / 2| ≤ 1 := by
  classical
  constructor
  · have k : PairBox (∏ i ∈ s, u i) (∏ i ∈ s, v i) (∏ i ∈ s, q i) := by
      induction s using Finset.induction_on with
      | empty => simp only [prod_empty]; exact ⟨by norm_num, by norm_num, by norm_num, by norm_num⟩
      | @insert a s ha ih =>
        simp only [prod_insert ha]
        exact (h a).mul ih
    exact abs_le.mpr ⟨by linarith only [k.lower],
      by linarith only [k.left.1, k.right.1, (abs_le.mp k.signed).2]⟩
  · induction s using Finset.induction_on with
    | empty => simp
    | @insert a s ha ih =>
      simp only [prod_insert ha]
      refine tensor_step ?_ ih
      have k := h a
      rw [abs_of_nonneg (div_nonneg (add_nonneg k.left.1 k.right.1) (by norm_num : (0 : ℝ) ≤ 2))]
      rw [← le_sub_iff_add_le', abs_le]
      constructor <;> linarith only [k.lower, (abs_le.mp k.signed).2]

/-- Rescale the surviving prefix weights while keeping the two cube bounds.
    The normalization a*(M-1)=L-1 also permits M=L=1. -/
theorem scale {R B a M L d : ℝ} (hm : 0 < M) (hd : L ≤ d)
    (ha : 0 ≤ a ∧ a ≤ 1) (norm : a*(M-1) = L-1)
    (r : 0 ≤ R ∧ R ≤ M) (b : 0 ≤ B ∧ B ≤ M-1) (pair : |R-B| ≤ 1) :
    |L/M*R - a*B| ≤ 1 ∧ |a*B| ≤ d-1 := by
  have eq : L/M*R - a*B = a*(R-B) + (1-a)*(R/M) := by
    rw [show L = a*M+(1-a) by linarith only [norm]]
    field_simp
    ring
  constructor
  · have n : 0 ≤ 1-a := sub_nonneg.mpr ha.2
    have m : |R/M| ≤ 1 := by
      rw [abs_of_nonneg (div_nonneg r.1 hm.le)]
      exact (div_le_one hm).mpr r.2
    rw [eq]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul, abs_of_nonneg ha.1, abs_of_nonneg n]
    exact (add_le_add (mul_le_of_le_one_right ha.1 pair)
      (mul_le_of_le_one_right n m)).trans (by linarith)
  · rw [abs_of_nonneg (mul_nonneg ha.1 b.1)]
    exact (mul_le_mul_of_nonneg_left b.2 ha.1).trans (norm.le.trans (sub_le_sub hd (le_refl 1)))

theorem bound {R B p q d : ℝ} (hd : 1 < d)
    (h : |R-B| ≤ 1) (hB : |B| ≤ d-1) (hp : |p| + |q-p| ≤ 1) :
    |R*p - B*((d*p-q)/(d-1))| ≤ 1 := by
  have hd' : 0 < d-1 := sub_pos.mpr hd
  have hdiv : |B/(d-1)| ≤ 1 := by
    rw [abs_div, abs_of_pos hd', div_le_iff₀ hd', one_mul]
    exact hB
  rw [show R*p - B*((d*p-q)/(d-1)) = (R-B)*p + (B/(d-1))*(q-p) by
        field_simp; ring]
  refine (abs_add_le _ _).trans (le_trans ?_ hp)
  rw [abs_mul, abs_mul]
  exact add_le_add (mul_le_of_le_one_left (abs_nonneg _) h)
    (mul_le_of_le_one_left (abs_nonneg _) hdiv)

/-- Rp, Bp are prefix weights, ps a suffix weight on the one-side,
    qs a signed weight, with (d*ps-qs)/(d-1) supported on the zero-side.
    Exactness is used only on the two agreeing products of supports. -/
theorem mass (Rp Bp : U → ℝ) (ps qs : V → ℝ) (d : ℝ) (hd : 1 < d)
    (x : Fin t → U → ℝ) (y : Fin t → V → ℝ) (c : Fin t → ℝ)
    (norm : ∑ v, ps v = 1)
    (good : ∀ a b, Rp a ≠ 0 → ps b ≠ 0 → (∑ j, c j * (x j a * y j b)) = 1)
    (bad : ∀ a b, Bp a ≠ 0 → (d*ps b-qs b)/(d-1) ≠ 0 →
      (∑ j, c j * (x j a * y j b)) = 0)
    (small : ∀ j, |test Rp (x j) - test Bp (x j)| ≤ 1)
    (blue : ∀ j, |test Bp (x j)| ≤ d-1)
    (pair : ∀ j, |test ps (y j)| + |test qs (y j) - test ps (y j)| ≤ 1) :
    (∑ a, Rp a) ≤ ∑ j, |c j| := by
  let ts := fun b => (d*ps b-qs b)/(d-1)
  have h1 := integrate Rp ps x y c 1 good
  have h0 := integrate Bp ts x y c 0 bad
  rw [norm, mul_one, mul_one] at h1
  rw [mul_zero] at h0
  have calcT (j) : test ts (y j) = (d*test ps (y j) - test qs (y j))/(d-1) := by
    simp only [ts, test, div_eq_mul_inv, mul_right_comm _ (d-1)⁻¹, sub_mul,
      mul_assoc, Finset.sum_mul, Finset.mul_sum, Finset.sum_sub_distrib]
  rw [← h1, ← sub_zero (∑ j, c j * _), ← h0, ← Finset.sum_sub_distrib]
  apply sum_le_sum
  intro j _
  rw [← mul_sub, calcT]
  refine (le_abs_self _).trans ?_
  rw [abs_mul]
  exact mul_le_of_le_one_right (abs_nonneg _) (bound hd (small j) (blue j) (pair j))

end Coupling
#print axioms diagonal
#print axioms tensor_step
#print axioms rectangle
#print axioms products
#print axioms scale
#print axioms mass
end AgreementCost
