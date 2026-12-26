import Mathlib.Tactic.Linarith

namespace ExtremeTransfers

variable {ι : Type*} (v : ι → ι → ℤ)

/-- At the marked index add two. Elsewhere take at most one.
The total-preserving choice in the argument has two donors. -/
structure Direction : Prop where
  marked : ∀ i, v i i = 2
  other : ∀ i j, i ≠ j → -1 ≤ v i j ∧ v i j ≤ 0

structure Source (x : ι → ℤ) (i : ι) (score : ℤ) : Prop where
  top : ∀ r, x r ≤ x i
  lower : ∀ r, score ≤ x i + x r
  hits : ∃ r, score = x i + x r

def move (x : ι → ℤ) (i : ι) (k : ℤ) : ι → ℤ := fun r => x r + k * v i r

variable {v} {i j : ι} {x y : ι → ℤ} {a b k l : ℤ}

/-- The marked index can be read off the image, even for an old tie. -/
theorem unique_top (d : Direction v) (s : Source x i a) (pos : 0 < k)
    (ne : i ≠ j) : move v x i k j < move v x i k i := by
  unfold move
  rw [d.marked]
  linarith only [s.top j, pos, mul_nonpos_of_nonneg_of_nonpos pos.le (d.other i j ne).2]

/-- A longer forward step cannot end at the same old score. -/
theorem increase (d : Direction v) (s : Source x i a) (t : Source y i b)
    (longer : k < l) (eq : move v x i k = move v y i l) : b < a := by
  obtain ⟨r, hr⟩ := s.hits
  have hi := congrFun eq i
  have ht := congrFun eq r
  unfold move at hi ht
  rw [d.marked] at hi
  have delta : 0 ≤ v i r + 1 := by
    by_cases e : i = r
    · subst r
      rw [d.marked]
      decide
    · linarith [(d.other i r e).1]
  linarith only [hr, hi, ht, t.lower r, longer,
    mul_nonneg (sub_nonneg.mpr longer.le) delta]

/-- All targets of all marked sources of the same score are distinct.
Negate the counts for the minimum version. -/
theorem injective_marks (d : Direction v) (s : Source x i a) (t : Source y j a)
    (pk : 0 < k) (pl : 0 < l) (eq : move v x i k = move v y j l) :
    i = j ∧ k = l ∧ x = y := by
  have same : i = j := by
    by_contra ne
    have hx := unique_top d s pk ne
    rw [eq] at hx
    exact (lt_asymm hx (unique_top d t pl (Ne.symm ne)))
  subst j
  have steps : k = l := by
    rcases lt_trichotomy k l with alt | alt | alt
    · exact False.elim (lt_irrefl _ (increase d s t alt eq))
    · exact alt
    · exact False.elim (lt_irrefl _ (increase d t s alt eq.symm))
  subst l
  refine ⟨rfl, rfl, ?_⟩
  funext r
  exact add_right_cancel (show x r + k*v i r = y r + k*v i r from congrFun eq r)

#print axioms unique_top
#print axioms increase
#print axioms injective_marks

end ExtremeTransfers
