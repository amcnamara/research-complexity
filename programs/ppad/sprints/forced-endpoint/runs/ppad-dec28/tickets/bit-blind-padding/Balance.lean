import Mathlib.Data.Matrix.Rank

/- A signed matching on arbitrary finite row and column sets.
   Each entry is the sum over the crossing labels using precisely that pair. -/
namespace BlindBalance

open Matrix

variable {E B R : Type} [Fintype E] [DecidableEq E]
  [Fintype B] [DecidableEq B] [Fintype R] [DecidableEq R]

def wt (s : E → Bool) (e : E) : ℚ := if s e then 1 else -1

def col (f : E → B) (w : E → ℚ) : Matrix B E ℚ :=
  of fun b i => if b = f i then w i else 0

def pick (f : E → B) (w : E → ℚ) : Matrix E B ℚ :=
  of fun i b => if b = f i then w i else 0

def cut (f : E → B) (g : E → R) (s : E → Bool) : Matrix B R ℚ :=
  col f (wt s) * pick g (fun _ => 1)

omit [Fintype E] in
theorem recover (f : E → B) (hf : Function.Injective f) (w : E → ℚ)
    (hw : ∀ i, w i * w i = 1) :
    pick f w * col f w = 1 := by
  ext i j
  by_cases e : i = j
  · subst j
    simp [mul_apply, pick, col, hw]
  · simp [mul_apply, pick, col, hf.eq_iff, one_apply, e, Ne.symm e]

theorem matching_rank (f : E → B) (g : E → R)
    (hf : Function.Injective f) (hg : Function.Injective g) (s : E → Bool) :
    (cut f g s).rank = Fintype.card E := by
  have hw : ∀ i, wt s i * wt s i = 1 := by
    intro i
    unfold wt
    split <;> simp
  have right := recover g hg (fun _ => (1 : ℚ)) (by simp)
  have undo :
      pick f (wt s) * (cut f g s * col g (fun _ => 1)) = 1 := by
    rw [cut, Matrix.mul_assoc, right, Matrix.mul_one, recover f hf _ hw]
  apply le_antisymm
  · exact (rank_mul_le_left _ _).trans (rank_le_card_width _)
  · rw [← Matrix.rank_one (R := ℚ), ← undo]
    exact (rank_mul_le_right _ _).trans (rank_mul_le_left _ _)

theorem matching_variation (f : E → B) (g : E → R)
    (hf : Function.Injective f) (s : E → Bool) :
    ∑ b, ∑ r, |cut f g s b r| = (Fintype.card E : ℚ) := by
  have unit : ∀ i, |wt s i| = 1 := by
    intro i
    unfold wt
    split <;> simp
  have entry : ∀ b r, |cut f g s b r| =
      ∑ i, (if b = f i then (if r = g i then (1 : ℚ) else 0) else 0) := by
    intro b r
    by_cases h : ∃ i, b = f i
    · obtain ⟨i, rfl⟩ := h
      rw [cut, mul_apply, Finset.sum_eq_single i]
      · by_cases k : r = g i <;> simp [col, pick, hf.eq_iff, k, unit]
      · intro j _ hj
        simp [col, hf.eq_iff, Ne.symm hj]
      · simp
    · push_neg at h
      simp [cut, mul_apply, col, h]
  simp_rw [entry]
  rw [Finset.sum_comm]
  simp_rw [show ∀ r, (∑ b, ∑ i, (if b = f i then (if r = g i then (1 : ℚ) else 0) else 0))
      = ∑ i, (if r = g i then (1 : ℚ) else 0) from by
        intro r
        rw [Finset.sum_comm]
        simp]
  rw [Finset.sum_comm]
  simp

-- The order of pairs is immaterial. One sign per original crossing, plus
-- one of each sign for every red vertex missing a blue successor.
def signs : List (Bool × Bool) → List Bool
  | [] => []
  | (a,d) :: rest =>
    (if a then [true] else []) ++ (if d then [false] else [true,false]) ++ signs rest

theorem counts (xs : List (Bool × Bool)) :
    (signs xs).count false = xs.length ∧
    (signs xs).count true + (xs.map Prod.snd).count true =
      xs.length + (xs.map Prod.fst).count true := by
  induction xs with
  | nil => simp [signs]
  | cons x xs ih =>
    obtain ⟨a,d⟩ := x
    cases a <;> cases d <;> simp [signs, List.count_cons] <;> omega

#print axioms matching_rank
#print axioms matching_variation
#print axioms counts
end BlindBalance
