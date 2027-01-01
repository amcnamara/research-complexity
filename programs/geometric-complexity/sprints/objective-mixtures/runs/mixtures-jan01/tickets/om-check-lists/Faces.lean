import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A least-cardinality winner list on a relatively open family. -/
namespace WinnerFaces
open Finset
open scoped Classical
noncomputable section

variable {Q : Type*} [Fintype Q]

def best (a : Q → ℝ) : Finset Q := univ.filter fun i => ∀ j, a j ≤ a i

def mix (a b : Q → ℝ) (t : ℝ) (i : Q) := (1-t) * a i + t * b i

theorem winner (a : Q → ℝ) (i : Q) : i ∈ best a ↔ ∀ j, a j ≤ a i := by
  simp [best]

/-- Uniformly preserve every originally strict comparison at small steps. -/
theorem gaps {I : Type*} (S : Finset I) (a b : I → ℝ) :
    ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∀ t : ℝ, 0 < t → t ≤ δ →
      ∀ i ∈ S, 0 < a i → 0 < (1-t) * a i + t * b i := by
  induction S using Finset.induction_on with
  | empty => exact ⟨1/2, by linarith, by linarith, by simp⟩
  | @insert i S _ ih =>
    obtain ⟨δ, hd, hd', h⟩ := ih
    by_cases ha : 0 < a i
    · have denom : 0 < |b i - a i| + 1 := by linarith [abs_nonneg (b i - a i)]
      refine ⟨min δ (a i / (|b i - a i|+1)), lt_min hd (div_pos ha denom),
        lt_of_le_of_lt (min_le_left _ _) hd', ?_⟩
      intro t ht ht' j hj hj'
      rcases mem_insert.mp hj with e | e
      · subst j
        have hb := (le_div_iff₀ denom).mp (le_min_iff.mp ht').2
        have hc := mul_le_mul_of_nonneg_left (neg_le_abs (b i - a i)) ht.le
        linarith
      · exact h t ht (le_min_iff.mp ht').1 j e hj'
    · refine ⟨δ, hd, hd', ?_⟩
      intro t ht ht' j hj hj'
      rcases mem_insert.mp hj with e | e
      · exact (ha (e ▸ hj')).elim
      · exact h t ht ht' j e hj'

/-- Perturbing towards another mask keeps just the best vertices of the
    original winner list for that mask. Outside comparisons can be arbitrary. -/
theorem restrict (a b : Q → ℝ) :
    ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∀ t : ℝ, 0 < t → t ≤ δ →
      best (mix a b t) = (best a).filter (fun i => ∀ j ∈ best a, b j ≤ b i) := by
  obtain ⟨δ, hd, hd', h⟩ := gaps (univ : Finset (Q × Q))
    (fun p => a p.1 - a p.2) (fun p => b p.1 - b p.2)
  refine ⟨δ, hd, hd', ?_⟩
  intro t ht ht'
  have strict (i j : Q) (lt : a j < a i) : mix a b t j < mix a b t i := by
    have hgap : 0 < (1-t) * (a i-a j) + t * (b i-b j) :=
      h t ht ht' (i,j) (mem_univ _) (sub_pos.mpr lt)
    unfold mix
    linarith
  ext i
  rw [mem_filter, winner]
  constructor
  · intro hi
    have old : i ∈ best a := by
      apply (winner a _).mpr
      intro j
      exact le_of_not_gt (fun lt => not_lt_of_ge (hi j) (strict j i lt))
    refine ⟨old, ?_⟩
    intro j hj
    have eq := le_antisymm ((winner _ _).mp old j) ((winner _ _).mp hj i)
    have cmp := hi j
    unfold mix at cmp
    rw [eq] at cmp
    exact le_of_mul_le_mul_left (le_of_add_le_add_left cmp) ht
  · rintro ⟨old, bound⟩ j
    rcases ((winner _ _).mp old j).lt_or_eq with lt | eq
    · exact (strict i j lt).le
    · have hj : j ∈ best a := (winner _ _).mpr (fun k => by rw [eq]; exact (winner _ _).mp old k)
      unfold mix
      rw [eq]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (bound j hj) ht.le)

/-- A minimal list in a family closed under small positive steps toward
    each specified direction ties on every one of those directions. -/
theorem simultaneous (A B : Set (Q → ℝ)) (ha : A.Nonempty)
    (steps : ∀ a ∈ A, ∀ b ∈ B, ∃ δ : ℝ, 0 < δ ∧
      ∀ t : ℝ, 0 < t → t ≤ δ → mix a b t ∈ A) :
    ∃ a ∈ A, ∀ b ∈ B, ∀ i ∈ best a, ∀ j ∈ best a, b i = b j := by
  have ex : ∃ n : ℕ, ∃ a ∈ A, (best a).card = n := by
    obtain ⟨a, h⟩ := ha
    exact ⟨_, a, h, rfl⟩
  obtain ⟨a, h, eq⟩ := Nat.find_spec ex
  refine ⟨a, h, ?_⟩
  intro b hb
  obtain ⟨u, hu, inside⟩ := steps a h b hb
  obtain ⟨v, hv, _, rule⟩ := restrict a b
  have pos := lt_min hu hv
  have mem := inside (min u v) pos (min_le_left _ _)
  have card : (best a).card ≤ (best (mix a b (min u v))).card := by
    rw [eq]
    exact Nat.find_min' ex ⟨_, mem, rfl⟩
  rw [rule _ pos (min_le_right _ _)] at card
  have same := eq_of_subset_of_card_le (filter_subset _ _) card
  intro i hi j hj
  have fi := same.symm ▸ hi
  have fj := same.symm ▸ hj
  exact le_antisymm ((mem_filter.mp fj).2 i hi) ((mem_filter.mp fi).2 j hj)

/-- Each child may use its own positive step. No strict gap between
    co-winners is required. -/
theorem retain (a b : Q → ℝ) (tie : ∀ i ∈ best a, ∀ j ∈ best a, b i = b j) :
    ∃ δ : ℝ, 0 < δ ∧ δ < 1 ∧ ∀ t : ℝ, 0 < t → t ≤ δ →
      best (mix a b t) = best a := by
  obtain ⟨δ, hd, hd', rule⟩ := restrict a b
  refine ⟨δ, hd, hd', ?_⟩
  intro t ht ht'
  rw [rule t ht ht']
  exact filter_true_of_mem (fun i hi j hj => (tie j hj i hi).le)

#print axioms winner
#print axioms gaps
#print axioms restrict
#print axioms simultaneous
#print axioms retain

end
end WinnerFaces
