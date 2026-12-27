import Std

/- An inversion transcript follows the inputs of the NOT gates in a
   topological order. At each prefix the next exposed predicate is
   positive. A *fixed* reference follows only one path in the tree. -/
open scoped Classical
namespace ClipRank

inductive Tree (X : Type) : Nat → Type where
  | leaf (out : X → Prop) : Tree X 0
  | step {d : Nat} (test : X → Prop) (zero one : Tree X d) : Tree X (d+1)

variable {X : Type} {d : Nat}
def inc (le : X → X → Prop) (f : X → Prop) :=
  ∀ x y, le x y → f x → f y

def positive (le : X → X → Prop) : {d : Nat} → Tree X d → Prop
  | _, .leaf out => inc le out
  | _, .step t l r => inc le t ∧ positive le l ∧ positive le r

noncomputable def rank : {d : Nat} → Tree X d → X → Nat
  | _, .leaf _, _ => 0
  | _, .step (d := j) t l r, x => if t x then 2^j + rank r x else rank l x

def answer : {d : Nat} → Tree X d → X → Prop
  | _, .leaf out, x => out x
  | _, .step t l r, x => if t x then answer r x else answer l x

-- With tie true, pass ties unconditionally. With tie false, pass
-- them only when the exposed output holds. Branch choice is static.
def compareAt (tie : Prop) : {d : Nat} → Tree X d → Nat → X → Prop
  | _, .leaf out, p, x => p = 0 ∧ (tie ∨ out x)
  | _, .step (d := j) t l r, p, x =>
    if p < 2^j then t x ∨ compareAt tie l p x
    else t x ∧ compareAt tie r (p - 2^j) x

theorem bounded (s : Tree X d) (x : X) : rank s x < 2^d := by
  induction s with
  | leaf => simp [rank]
  | @step j t l r ihl ihr =>
    rw [rank, Nat.pow_succ]
    split <;> omega

theorem correct (s : Tree X d) (p : Nat) (tie : Prop) (x : X) :
    compareAt tie s p x ↔
      p < rank s x ∨ (p = rank s x ∧ (tie ∨ answer s x)) := by
  induction s generalizing p with
  | leaf out => simp [compareAt,rank,answer]
  | @step j t l r ihl ihr =>
    have small := bounded l x
    by_cases low : p < 2^j
    · rw [compareAt, if_pos low, rank, answer]
      by_cases test : t x
      · rw [if_pos test]
        exact iff_of_true (.inl test) (.inl (by omega))
      · rw [if_neg test, if_neg test, or_iff_right test, ihl]
    · rw [compareAt, if_neg low, rank, answer]
      by_cases test : t x
      · rw [if_pos test, if_pos test, and_iff_right test, ihr]
        rw [show (p - 2^j < rank r x) = (p < 2^j + rank r x) from propext (by omega),
            show (p - 2^j = rank r x) = (p = 2^j + rank r x) from propext (by omega)]
      · rw [if_neg test]
        exact iff_of_false (fun h => test h.1)
          (fun h => h.elim (fun _ => by omega) (fun h => by have := h.1; omega))

theorem frozen (le : X → X → Prop) (s : Tree X d) (pos : positive le s)
    (p : Nat) (tie : Prop) : inc le (compareAt tie s p) := by
  induction s generalizing p with
  | leaf out =>
    intro x y xy h
    exact ⟨h.1,h.2.imp_right (pos x y xy)⟩
  | @step j t l r ihl ihr =>
    intro x y xy h
    rw [compareAt] at h ⊢
    by_cases low : p < 2^j
    · rw [if_pos low] at h ⊢
      exact h.imp (pos.1 x y xy) (ihl pos.2.1 p x y xy)
    · rw [if_neg low] at h ⊢
      exact ⟨pos.1 x y xy h.1,ihr pos.2.2 _ x y xy h.2⟩

theorem cut (s : Tree X d) (p : Nat) (x : X) :
    compareAt True s p x ↔ p ≤ rank s x := by
  rw [correct]
  simp
  omega

theorem monotone (le : X → X → Prop) (s : Tree X d) (pos : positive le s)
    (x y : X) (xy : le x y) : rank s x ≤ rank s y :=
  (cut s _ y).mp (frozen le s pos _ True x y xy ((cut s _ x).mpr (Nat.le_refl _)))

theorem raiseOrAnswer (le : X → X → Prop) (s : Tree X d) (pos : positive le s)
    (x y : X) (xy : le x y) :
    compareAt False s (rank s x) y ↔ rank s x < rank s y ∨ answer s y := by
  have h := monotone le s pos x y xy
  rw [correct, false_or]
  by_cases eq : rank s x = rank s y
  · rw [and_iff_right eq]
  · exact iff_of_true (.inl (by omega)) (.inl (by omega))

theorem strictGap (u v yes no cap : Nat) (first : yes ≤ u)
    (last : v + no ≤ cap) (gap : cap < yes + no) :
    yes ≤ u ∧ ¬ yes ≤ v := by omega

#print axioms bounded
#print axioms correct
#print axioms frozen
#print axioms cut
#print axioms monotone
#print axioms raiseOrAnswer
#print axioms strictGap
end ClipRank
