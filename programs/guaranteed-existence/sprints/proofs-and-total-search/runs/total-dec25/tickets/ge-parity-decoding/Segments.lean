import Decode
import Split

/-! A path with two prefix tests and a final suffix decoder.
Use padded parts of the input as labels, reusing the row operations from Split. -/

namespace Segments
open Residual Agreement Decoding Finset
open Split (pref mix first last)
open scoped Classical
noncomputable section
variable {t q r : ℕ}

abbrev Node (t : ℕ) := Option (Input t × Option (Input t))
def mid (p : Input t) : Node t := some (p,none)
def terminal (p h : Input t) : Node t := some (p,some h)
def label (_ : Node t) : Tag t := fun _ _ => false

variable (A B : Finset (Fin t)) (F : Input t → Tag t)

def nextNode : Pointer (Node t) t
  | none, x => some (mid (pref A x))
  | some (p,none), x => some (terminal p (pref B x))
  | some (_,some _), _ => none

def prevNode : Pointer (Node t) t
  | none, _ => none
  | some (p,none), x => if p = pref A x then some none else none
  | some (p,some _), x => if p = pref A x then some (mid p) else none

def seenNext : Log (Node t) t
  | none, _ => A
  | some (_,none), _ => B
  | some (_,some _), _ => ∅

def report : Answer (Node t) t
  | some (p,some h), x => F (mix (A ∪ B) (mix A p h) x)
  | _, _ => fun _ _ => false

theorem next_budget (h : A.card ≤ q) (g : B.card ≤ q) :
    Budget label q (nextNode A B) (seenNext A B) := by
  rintro (_ | ⟨p, _ | w⟩) x
  · refine ⟨h, ?_⟩
    intro y eq hr
    simp only [seenNext,nextNode,first eq (A := A) hr,and_self]
  · refine ⟨g, ?_⟩
    intro y eq hr
    simp only [seenNext,nextNode,first eq (A := B) hr,and_self]
  · simp [seenNext,nextNode]

theorem prev_budget (h : A.card ≤ q) :
    Budget label q (prevNode A) (fun _ _ => A) := by
  intro v x
  refine ⟨h,?_⟩
  intro y eq hr
  have hh := first eq hr
  rcases v with (_ | ⟨p, _ | w⟩) <;> simp [prevNode,hh]

theorem decoder_budget (h : (A ∪ B)ᶜ.card ≤ r) :
    Decoder label r (report A B F) (fun _ _ => (A ∪ B)ᶜ) := by
  rintro (_ | ⟨p, _ | w⟩) x <;> refine ⟨h,?_⟩ <;> intro y eq hr
  · simp [report]
  · simp [report]
  · simp only [report,last eq hr (mix A p w),and_self]

theorem retained (x : Input t) (u v : Node t) :
    edge (nextNode A B) (prevNode A) x u v =
    (if u = none ∧ v = mid (pref A x) then 1 else 0) +
    (if u = mid (pref A x) ∧ v = terminal (pref A x) (pref B x) then 1 else 0) := by
  rcases u with (_ | ⟨p, _ | w⟩) <;> rcases v with (_ | ⟨r, _ | z⟩) <;>
    simp [edge,nextNode,prevNode,mid,terminal] <;>
    split_ifs <;> simp_all

theorem flux (x : Input t) (v : Node t) :
    flow (nextNode A B) (prevNode A) x v =
      (if v = terminal (pref A x) (pref B x) then 1 else 0) - (if v = none then 1 else 0) := by
  simp only [flow,Fintype.sum_bool,incidence,if_true,Bool.false_eq_true,if_false,
    ← sub_eq_add_neg,sum_sub_distrib,retained,sum_add_distrib]
  simp [ite_and,← sum_filter]
  omega

theorem assemble (x : Input t) :
    report A B F (terminal (pref A x) (pref B x)) x = F x := by
  simp only [terminal, report]
  apply congrArg F
  ext i <;> by_cases e : i ∈ A <;> by_cases g : i ∈ B <;> simp [mix,pref,e,g]

/-- The table F is nonuniform and supplied as a premise. -/
theorem upper (ok : ∀ x, Valid x (F x)) (enough : t ≤ 2*q+r) :
    ∃ s p : Pointer (Node t) t, ∃ a : Answer (Node t) t, ∃ R T K : Log (Node t) t,
      Budget label q s R ∧ Budget label q p T ∧ Decoder label r a K ∧
      (∀ x, p none x = none) ∧ (∀ x, flow s p x none = -1) ∧
      ∀ x v, v ≠ none → flow s p x v ≠ 0 → Valid x (a v x) := by
  have hi : min q t ≤ (univ : Finset (Fin t)).card := by simp
  obtain ⟨I,_,hI⟩ := exists_subset_card_eq hi
  have hj : min q (t-I.card) ≤ Iᶜ.card := by rw [card_compl,Fintype.card_fin]; omega
  obtain ⟨J,hsub,hJ⟩ := exists_subset_card_eq hj
  have hd : Disjoint I J :=
    disjoint_left.mpr fun _ h1 h2 => (mem_compl.mp (hsub h2)) h1
  have hc : (I ∪ J)ᶜ.card ≤ r := by
    rw [card_compl,Fintype.card_fin,card_union_of_disjoint hd]
    omega
  refine ⟨nextNode I J, prevNode I, report I J F, seenNext I J, fun _ _ => I,
    fun _ _ => (I ∪ J)ᶜ, next_budget _ _ (by omega) (by omega),
    prev_budget _ (by omega), decoder_budget _ _ F hc, fun _ => rfl, ?_, ?_⟩
  · intro x
    simp [flux,terminal]
  · intro x v ne nz
    by_cases e : v = terminal (pref I x) (pref J x)
    · subst v; rw [assemble]; exact ok x
    simp [flux,ne,e] at nz

#print axioms Segments.upper
end
end Segments
