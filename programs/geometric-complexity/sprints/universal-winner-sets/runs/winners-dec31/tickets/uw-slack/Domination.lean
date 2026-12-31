import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
Losses at prices having at least k winners. Geometry supplies witnesses for
individual winning words, nested positive faces for shared auxiliary vertices,
and a finite collection of common linearity cones with a named winner.
-/
namespace ListLoss
open Finset
variable {W X R Z I : Type*}

def Compatible (S : W → Set X) (F : W → Set R) : Prop :=
  ∀ v x, x ∈ S v → ∃ r ∈ F v, ∀ w, r ∈ F w → x ∈ S w

/-- One translated point per winning word suffices. The negative loss
    at other rows is nonnegative, even if the translation changes with x. -/
theorem from_losses (S : W → Set X) (F : W → Set R)
    (u : W → X → ℝ) (p : W → R → ℝ)
    (hu : ∀ w x, 0 ≤ u w x) (hz : ∀ w x, u w x = 0 → x ∈ S w)
    (hp : ∀ w r, r ∈ F w → p w r = 0)
    (h : ∀ v x, x ∈ S v → ∃ r ∈ F v, ∀ w, u w x ≤ p w r) :
    Compatible S F := by
  intro v x hx
  obtain ⟨r, hr, hle⟩ := h v x hx
  refine ⟨r, hr, fun w hw => hz w x (le_antisymm ?_ (hu w x))⟩
  exact (hle w).trans_eq (hp w r hw)

/-- A common auxiliary optimizer forces the inclusion in one specific
    direction when the test list contains an outsider. -/
theorem transfer {S : W → Set X} {F : W → Set R} (h : Compatible S F)
    {v w : W} (ord : F v ⊆ F w ∨ F w ⊆ F v)
    {y : X} (hy : y ∈ S w) (hn : y ∉ S v) : S v ⊆ S w := by
  rcases ord with incl | incl
  · intro x hx
    obtain ⟨r, hr, hwin⟩ := h v x hx
    exact hwin w (incl hr)
  · obtain ⟨r, hr, hwin⟩ := h w y hy
    exact (hn (hwin v (incl hr))).elim

/-- A common finite rate for *all* test prices and source optimizers.
    A nonnegative expansion of the two losses is needed only at the given
    x,z and it must keep a specified test winner on positive rays. -/
theorem uniform [Fintype I] [Fintype X] [Fintype Z]
    (S : W → Set X) (F : W → Set R) (A : W → Set Z)
    (h : Compatible S F)
    (ord : ∀ v w z, z ∈ A v → z ∈ A w → F v ⊆ F w ∨ F w ⊆ F v)
    (u : W → X → ℝ) (d : W → Z → ℝ)
    (hu : ∀ w x, 0 ≤ u w x) (hd : ∀ w z, 0 ≤ d w z)
    (zu : ∀ w x, x ∈ S w → u w x = 0)
    (zd : ∀ w z, d w z = 0 → z ∈ A w)
    (g : I → W)
    (rays : ∀ w y, y ∈ S w → ∀ x z, ∃ c : I → ℝ,
      (∀ i, 0 ≤ c i) ∧ (∀ i, 0 < c i → y ∈ S (g i)) ∧
      u w x = ∑ i, c i * u (g i) x ∧ d w z = ∑ i, c i * d (g i) z) :
    ∃ C : ℝ, 0 < C ∧ ∀ v w x z, x ∈ S v → z ∈ A v →
      (S v ⊆ S w ∨ ∃ y ∈ S w, y ∉ S v) → u w x ≤ C * d w z := by
  classical
  let ratio : I × X × Z → ℝ := fun t => u (g t.1) t.2.1 / d (g t.1) t.2.2
  have nn (t : I × X × Z) (_ : t ∈ univ) : 0 ≤ ratio t :=
    div_nonneg (hu _ _) (hd _ _)
  let C := 1 + ∑ t, ratio t
  have hc : 0 < C := add_pos_of_pos_of_nonneg zero_lt_one (sum_nonneg nn)
  refine ⟨C, hc, ?_⟩
  intro v w x z hx ha side
  rcases side with incl | ⟨y, hy, hn⟩
  · rw [zu w x (incl hx)]
    exact mul_nonneg hc.le (hd w z)
  obtain ⟨c, cn, cy, cu, cd⟩ := rays w y hy x z
  rw [cu, cd, Finset.mul_sum]
  refine sum_le_sum ?_
  intro i _
  rcases (cn i).eq_or_lt with zero | pos
  · simp [← zero]
  rw [mul_left_comm C]
  apply mul_le_mul_of_nonneg_left _ pos.le
  rcases (hd (g i) z).eq_or_lt with zero | posd
  · have incl := transfer h (ord v (g i) z ha (zd _ _ zero.symm)) (cy i pos) hn
    rw [zu _ _ (incl hx), ← zero, mul_zero]
  apply (div_le_iff₀ posd).mp
  have b := single_le_sum nn (mem_univ (i, x, z))
  exact b.trans (le_add_of_nonneg_left zero_le_one)

/-- Hold the row and target word fixed while mixing auxiliary vertices. -/
theorem mixture {J : Type*} [Fintype J] (t d : J → ℝ) (u C : ℝ)
    (nt : ∀ j, 0 ≤ t j) (one : ∑ j, t j = 1)
    (h : ∀ j, 0 < t j → u ≤ C * d j) :
    u ≤ C * ∑ j, t j * d j := by
  calc
    u = ∑ j, t j * u := by rw [← Finset.sum_mul, one, one_mul]
    _ ≤ C * ∑ j, t j * d j := by
      rw [Finset.mul_sum]
      refine sum_le_sum ?_
      intro j _
      rcases (nt j).eq_or_lt with zero | pos
      · simp [← zero]
      rw [mul_left_comm C]
      exact mul_le_mul_of_nonneg_left (h j pos) pos.le

theorem pad (u d c m K base : ℝ) (h : u ≤ c * d) (hd : 0 ≤ d)
    (hb : 0 ≤ base) (hk : 0 ≤ K) (hm : K * c ≤ m) :
    K * u ≤ base + m * d := by
  calc
    K * u ≤ K * (c * d) := mul_le_mul_of_nonneg_left h hk
    _ = K * c * d := (mul_assoc _ _ _).symm
    _ ≤ m * d := mul_le_mul_of_nonneg_right hm hd
    _ ≤ base + m * d := le_add_of_nonneg_left hb

theorem no_shift (u d K B : ℝ) (h : K * u ≤ d) (hu : 1 ≤ u)
    (hk : 0 ≤ K) (hlt : B < K) : B < d := by
  exact hlt.trans_le ((le_mul_of_one_le_right hk hu).trans h)

#print axioms from_losses
#print axioms transfer
#print axioms uniform
#print axioms mixture
#print axioms pad
#print axioms no_shift
end ListLoss
