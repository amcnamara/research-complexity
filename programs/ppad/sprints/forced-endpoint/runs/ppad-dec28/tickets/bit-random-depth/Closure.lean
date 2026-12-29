import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace RandomClock
open Finset

variable {I : Type}
abbrev Word (I : Type) := I → Bool
abbrev Support (I : Type) := I → I → Prop

def localRows (F : Word I → Word I) (A : Support I) :=
  ∀ x y i, (∀ j, A i j → x j = y j) → F x i = F y i

def inside (W : Set I) (x : Word I) :=
  ∀ j, j ∉ W → x j = false

def relevant (W : Set I) (A : Support I) (i : I) :=
  ∃ j ∈ W, A i j

theorem zeroOutside {W : Set I} {F : Word I → Word I} {A : Support I}
    (h : localRows F A) {x : Word I} (inW : inside W x)
    (i : I) (miss : ¬ relevant W A i) :
    F x i = F (fun _ => false) i := by
  apply h
  intro j hj
  exact inW j (fun m => miss ⟨j,m,hj⟩)

/-- The read successor rows, and only those predecessor rows with inputs
    in W, suffice to evaluate every mutuality test encountered. -/
theorem stepKnown {W : Set I} {S P : Word I → Word I} {F G : Support I}
    (sf : localRows S F) (pg : localRows P G)
    (init : inside W (S (fun _ => false))) (pz : P (fun _ => false) = fun _ => false)
    (closed : ∀ i, relevant W F i → i ∈ W)
    (s p : Word I → Word I)
    (readS : ∀ x i, i ∈ W → s x i = S x i)
    (skipS : ∀ x i, i ∉ W → s x i = false)
    (readP : ∀ x i, relevant W G i → p x i = P x i)
    (skipP : ∀ x i, ¬ relevant W G i → p x i = false)
    (x : Word I) (inW : inside W x) :
    inside W (S x) ∧ s x = S x ∧ p (s x) = P (S x) := by
  have nxt : inside W (S x) := by
    intro i hi
    exact (zeroOutside sf inW i (fun e => hi (closed _ e))).trans (init i hi)
  have fwd : s x = S x := by
    funext i
    by_cases hi : i ∈ W
    · exact readS x i hi
    · exact (skipS x i hi).trans (nxt i hi).symm
  refine ⟨nxt,fwd,?_⟩
  rw [fwd]
  funext i
  by_cases hi : relevant W G i
  · exact readP _ _ hi
  rw [skipP _ _ hi,zeroOutside pg nxt _ hi,pz]

/-- Bucket slots at a specified prefix. Count both maps jointly. -/
theorem slots (rows : Finset I) (name : I → Nat) (ell p bucket : Nat)
    (one : ∀ i ∈ rows, name i / 2^(ell-p) = bucket)
    (cap : ∀ a, (rows.filter fun i => name i = a).card ≤ 2) :
    rows.card ≤ 2*2^(ell-p) := by
  have maps : ∀ i ∈ rows, name i % 2^(ell-p) ∈ range (2^(ell-p)) :=
    fun i _ => mem_range.mpr (Nat.mod_lt _ (by positivity))
  rw [← card_range (2^(ell-p))] -- only change the target cardinality
  refine card_le_mul_card_image_of_maps_to maps 2 ?_
  intro z _
  refine le_trans (card_le_card ?_) (cap (z + 2^(ell-p)*bucket))
  intro i hi
  obtain ⟨r,e⟩ := mem_filter.mp hi
  apply mem_filter.mpr
  refine ⟨r,?_⟩
  have h := Nat.mod_add_div (name i) (2^(ell-p))
  rw [one i r,e] at h
  exact h.symm

#print axioms stepKnown
#print axioms slots
end RandomClock
