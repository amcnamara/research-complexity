import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
At least half of the successive edges of the integer parabola have
their maximizing prices on a single affine line of a prescribed slope.
-/
namespace AlignedAddition
open Finset

def gap (a b : ℝ) (j : ℕ) : ℝ := a + (2 * (j : ℝ) + 1) * b

lemma uniqueZero {a b : ℝ} (h : a ≠ 0 ∨ b ≠ 0) {j k : ℕ}
    (hj : gap a b j = 0) (hk : gap a b k = 0) : j = k := by
  by_cases hb : b = 0
  · subst b
    simp [gap] at hj
    exact False.elim (h.elim (· hj) (· rfl))
  have hc : ((j : ℝ) - k) * b = 0 := by
    unfold gap at hj hk
    linarith
  have hh := sub_eq_zero.mp ((mul_eq_zero.mp hc).resolve_right hb)
  exact_mod_cast hh

theorem majority (N : ℕ) {a b : ℝ} (h : a ≠ 0 ∨ b ≠ 0) :
    ∃ s : ℝ, (s = 1 ∨ s = -1) ∧
      N ≤ #((range (2*N)).filter fun j => 0 < s * gap a b j) := by
  let G := range (2*N)
  let Z := G.filter fun j => gap a b j = 0
  let P := G.filter fun j => 0 < gap a b j
  let Q := G.filter fun j => gap a b j < 0
  have hz : #Z ≤ 1 := by
    apply card_le_one.mpr
    intro j hj k hk
    exact uniqueZero h (mem_filter.mp hj).2 (mem_filter.mp hk).2
  have all : G ⊆ P ∪ Q ∪ Z := by
    intro i hi
    rcases lt_trichotomy 0 (gap a b i) with pos | eq | neg
    · exact mem_union_left _ (mem_union_left _ (mem_filter.mpr ⟨hi, pos⟩))
    · exact mem_union_right _ (mem_filter.mpr ⟨hi, eq.symm⟩)
    · exact mem_union_left _ (mem_union_right _ (mem_filter.mpr ⟨hi, neg⟩))
  have hcard : 2*N ≤ #P + #Q + #Z := by
    calc
      2*N = #G := (card_range _).symm
      _ ≤ #((P ∪ Q) ∪ Z) := card_le_card all
      _ ≤ _ := (card_union_le _ _).trans (Nat.add_le_add_right (card_union_le _ _) _)
  by_cases hp : N ≤ #P
  · exact ⟨1, Or.inl rfl, by simpa [P, G] using hp⟩
  have hq : N ≤ #Q := by omega
  exact ⟨-1, Or.inr rfl, by simpa [Q, G] using hq⟩

noncomputable def knot (a b s : ℝ) (j : ℕ) : ℝ :=
  (s * ((2 * (j : ℝ) + 1) * a - b)) / gap a b j

def first (a b s t : ℝ) : ℝ := s*b + t*a
def second (a b s t : ℝ) : ℝ := -s*a + t*b

theorem crossing {a b s : ℝ} {j : ℕ} (h : 0 < s * gap a b j) :
    let t := knot a b s j
    second a b s t < 0 ∧ gap (first a b s t) (second a b s t) j = 0 := by
  have hd : gap a b j ≠ 0 := right_ne_zero_of_mul h.ne'
  have hs : 0 < a^2 + b^2 := by
    by_cases hb : b = 0
    · subst b
      simp [gap] at hd
      simpa using sq_pos_of_ne_zero hd
    nlinarith [sq_pos_of_ne_zero hb, sq_nonneg a]
  have id : second a b s (knot a b s j) * gap a b j = -s * (a^2 + b^2) := by
    unfold second knot
    field_simp
    unfold gap
    ring
  constructor
  · have neg : second a b s (knot a b s j) * (gap a b j)^2 < 0 := by
      rw [sq, ← mul_assoc, id]
      nlinarith [mul_pos h hs]
    exact neg_of_mul_neg_left neg (sq_nonneg _)
  · change gap (first _ _ _ (knot a b s j)) (second _ _ _ (knot a b s j)) j = 0
    simp only [first, second, knot, gap] at *
    field_simp
    ring



theorem distinct {a b s : ℝ} {j k : ℕ} (hj : 0 < s * gap a b j)
    (hk : 0 < s * gap a b k) (same : knot a b s j = knot a b s k) : j = k := by
  have cj := crossing hj
  have ck := crossing hk
  rw [same] at cj
  exact uniqueZero (Or.inr ck.1.ne) cj.2 ck.2

def score (a b : ℝ) (i : ℕ) : ℝ := i*a + (i:ℝ)^2*b

theorem exposed {a b : ℝ} {j : ℕ} (hb : b < 0) (hj : gap a b j = 0) :
    score a b (j+1) = score a b j ∧
    ∀ i : ℕ, score a b i ≤ score a b j := by
  unfold gap at hj
  constructor
  · simp only [score, Nat.cast_add, Nat.cast_one]
    linarith
  intro i
  have hz : 0 ≤ ((i:ℝ)-j)*((i:ℝ)-j-1) := by
    rcases le_or_gt i j with h | h
    · have hh : (i:ℝ) ≤ j := by exact_mod_cast h
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have hh : (j:ℝ) + 1 ≤ i := by exact_mod_cast (show j + 1 ≤ i from h)
      exact mul_nonneg (by linarith) (by linarith)
  have id : score a b i - score a b j =
      b * (((i:ℝ)-j)*((i:ℝ)-j-1)) := by
    unfold score
    nlinarith [congrArg (fun t : ℝ => ((i:ℝ) - j)*t) hj]
  exact sub_nonpos.mp (id ▸ mul_nonpos_of_nonpos_of_nonneg hb.le hz)

#print axioms AlignedAddition.majority
#print axioms AlignedAddition.crossing
#print axioms AlignedAddition.distinct
#print axioms AlignedAddition.exposed
end AlignedAddition
