import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi

/-! Fix all randomness outside one unselected block. The local latent
    choices can be independent pairs of names. The next query at any
    position may depend on the entire history across the block. -/
namespace RandomClock
open Finset

variable {I A B : Type}
abbrev History (I B : Type) := List (I → B)
abbrev Rule (I A B : Type) := History I B → I → A → B

def run (step : Rule I A B) (f : I → A) : Nat → History I B
  | 0 => []
  | k+1 =>
    let h := run step f k
    (fun i => step h i (f i)) :: h

def fits (step : Rule I A B) (i : I) (a : A) : History I B → Prop
  | [] => True
  | r::h => fits step i a h ∧ step h i a = r i

theorem run_iff (step : Rule I A B) (f : I → A) (h : History I B) :
    run step f h.length = h ↔ ∀ i, fits step i (f i) h := by
  induction h with
  | nil => simp [run,fits]
  | cons r h ih =>
    simp only [List.length_cons,run,List.cons.injEq,fits]
    constructor
    · rintro ⟨eq,past⟩ i
      exact ⟨ih.mp past i,by simpa only [past] using congrFun eq i⟩
    intro okay
    have e := ih.mpr (fun i => (okay i).1)
    refine ⟨?_,e⟩
    rw [e]
    exact funext (fun i => (okay i).2)

variable [Fintype I] [DecidableEq I] [DecidableEq B]

noncomputable def remaining (base : I → Finset A) (step : Rule I A B) (h : History I B) (i : I) :
    Finset A := by
  classical
  exact (base i).filter fun a => fits step i a h

theorem historyBox (base : I → Finset A) (step : Rule I A B) (h : History I B) :
    ((Fintype.piFinset base).filter fun f => run step f h.length = h) =
      Fintype.piFinset (remaining base step h) := by
  classical
  ext f
  simp only [remaining,mem_filter,Fintype.mem_piFinset,run_iff,forall_and]

theorem historyCount (base : I → Finset A) (step : Rule I A B) (h : History I B) :
    ((Fintype.piFinset base).filter fun f => run step f h.length = h).card =
      ∏ i, (remaining base step h i).card := by
  rw [historyBox,Fintype.card_piFinset]

/-- Conditional independence inside any history box. Use distinct
    coordinates for the two taps, then disjoint pairs of coordinates
    for any two different candidate rows. -/
theorem independent (box : I → Finset A) (f g : I → A → Prop)
    [∀ i, DecidablePred (f i)] [∀ i, DecidablePred (g i)]
    (sep : ∀ i, (∀ a, f i a) ∨ (∀ a, g i a)) :
    (Fintype.piFinset (fun i => (box i).filter fun a => f i a ∧ g i a)).card *
      (Fintype.piFinset box).card =
    (Fintype.piFinset (fun i => (box i).filter (f i))).card *
      (Fintype.piFinset (fun i => (box i).filter (g i))).card := by
  simp only [Fintype.card_piFinset]
  rw [← prod_mul_distrib,← prod_mul_distrib]
  apply prod_congr rfl
  intro i _
  rcases sep i with h | h
  · have eq : (box i).filter (f i) = box i := by ext; simp [h]
    simp [eq,h,Nat.mul_comm]
  · have eq : (box i).filter (g i) = box i := by ext; simp [h]
    simp [eq,h]

#print axioms run_iff
#print axioms historyBox
#print axioms historyCount
#print axioms independent
end RandomClock
