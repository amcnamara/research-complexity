import Agreement
import Mathlib.Data.Fintype.Option

/-! An arbitrary finite table may depend on every row. Each pointer of the
two-edge graph depends on only half. The prefix is padded to an input here. -/
namespace Split
open Residual Agreement Finset
open scoped Classical
noncomputable section
variable {t : ℕ}

abbrev Node (t : ℕ) := Option (Input t × Option (Tag t))

def mid (p : Input t) : Node t := some (p,none)
def terminal (p : Input t) (w : Tag t) : Node t := some (p,some w)

def label : Node t → Tag t
  | some (_,some w) => w
  | _ => fun _ _ => false

def mix (A : Finset (Fin t)) (p x : Input t) : Input t :=
  (fun i => if i ∈ A then p.1 i else x.1 i, fun i => if i ∈ A then p.2 i else x.2 i)
def pref (A : Finset (Fin t)) (x : Input t) := mix A x 0

theorem recombine (A : Finset (Fin t)) (x : Input t) : mix A (pref A x) x = x := by
  ext i <;> by_cases e : i ∈ A <;> simp [mix,pref,e]

theorem row {x y : Input t} {w : Tag t} (eq : readAt x w = readAt y w)
    (i : Fin t) (e : x.2 i = y.2 i) : x.1 i = y.1 i := by
  have a := congrFun eq i
  simp only [readAt,e] at a
  exact add_right_cancel a

theorem first {A : Finset (Fin t)} {x y : Input t} {w : Tag t}
    (eq : readAt x w = readAt y w) (h : ∀ i ∈ A, x.2 i = y.2 i) :
    pref A x = pref A y := by
  apply Prod.ext <;> funext i
  · by_cases hi : i ∈ A
    · simp [pref,mix,hi,row eq i (h i hi)]
    · simp [pref,mix,hi]
  · by_cases hi : i ∈ A
    · simp only [pref,mix,if_pos hi,h i hi]
    · simp [pref,mix,hi]

theorem last {A : Finset (Fin t)} {x y : Input t} {w : Tag t}
    (eq : readAt x w = readAt y w) (h : ∀ i ∈ Aᶜ, x.2 i = y.2 i) (p : Input t) :
    mix A p x = mix A p y := by
  apply Prod.ext <;> funext i
  · by_cases hi : i ∈ A
    · simp [mix,hi]
    · simp [mix,hi,row eq i (h i (mem_compl.mpr hi))]
  · by_cases hi : i ∈ A
    · simp [mix,hi]
    · simp only [mix,if_neg hi,h i (mem_compl.mpr hi)]

variable (A : Finset (Fin t)) (F : Input t → Tag t)

def nextNode : Pointer (Node t) t
  | none, x => some (mid (pref A x))
  | some (p,none), x => some (terminal p (F (mix A p x)))
  | some (_,some _), _ => none

def prevNode : Pointer (Node t) t
  | none, _ => none
  | some (p,none), x => if p = pref A x then some none else none
  | some (p,some _), x => if p = pref A x then some (mid p) else none

def seenNext : Log (Node t) t
  | none, _ => A
  | some (_,none), _ => Aᶜ
  | some (_,some _), _ => ∅

theorem next_budget (q : ℕ) (h : A.card ≤ q) (g : Aᶜ.card ≤ q) :
    Budget label q (nextNode A F) (seenNext A) := by
  rintro (_ | ⟨p, _ | w⟩) x
  · refine ⟨h, ?_⟩
    intro y eq hr
    simp only [seenNext,nextNode,first eq (A := A) hr,and_self]
  · refine ⟨g, ?_⟩
    intro y eq hr
    simp only [seenNext,nextNode,last eq (A := A) hr p,and_self]
  · simp [seenNext,nextNode]

theorem prev_budget (q : ℕ) (h : A.card ≤ q) :
    Budget label q (prevNode A) (fun _ _ => A) := by
  intro v x
  refine ⟨h,?_⟩
  intro y eq hr
  have hh := first eq hr
  rcases v with (_ | ⟨p, _ | w⟩) <;> simp [prevNode,hh]

theorem retained (x : Input t) (u v : Node t) :
    edge (nextNode A F) (prevNode A) x u v =
    (if u = none ∧ v = mid (pref A x) then 1 else 0) +
    (if u = mid (pref A x) ∧ v = terminal (pref A x) (F x) then 1 else 0) := by
  rcases u with (_ | ⟨p, _ | w⟩) <;> rcases v with (_ | ⟨r, _ | z⟩) <;>
    simp [edge,nextNode,prevNode,mid,terminal] <;>
    split_ifs <;> simp_all [recombine]
  next h g =>
    have hp := h.1.1.trans h.2.1
    exact g (by simpa only [hp, recombine] using h.1.2.symm)

theorem flux (x : Input t) (v : Node t) :
    flow (nextNode A F) (prevNode A) x v =
      (if v = terminal (pref A x) (F x) then 1 else 0) - (if v = none then 1 else 0) := by
  simp only [flow,Fintype.sum_bool,incidence,if_true,Bool.false_eq_true,if_false,
    ← sub_eq_add_neg,sum_sub_distrib,retained,sum_add_distrib]
  simp [ite_and,← sum_filter]
  omega

/-- Upper bound conditional only on a total choice table. -/
theorem upper (ok : ∀ x, Valid x (F x)) :
    ∃ s p : Pointer (Node t) t, ∃ R T : Log (Node t) t,
      Budget label ((t+1)/2) s R ∧ Budget label ((t+1)/2) p T ∧
      (∀ x, p none x = none) ∧ (∀ x, flow s p x none = -1) ∧
      ∀ x v, v ≠ none → flow s p x v ≠ 0 → Valid x (label v) := by
  have h : t/2 ≤ (univ : Finset (Fin t)).card := by simp; omega
  obtain ⟨I,_,hi⟩ := exists_subset_card_eq h
  have hc : Iᶜ.card ≤ (t+1)/2 := by
    rw [card_compl,Fintype.card_fin]; omega
  refine ⟨nextNode I F, prevNode I, seenNext I, fun _ _ => I,
    next_budget _ _ _ (by omega) hc, prev_budget _ _ (by omega), fun _ => rfl, ?_, ?_⟩
  · intro x
    simp [flux,terminal]
  · intro x v ne nz
    by_cases e : v = terminal (pref I x) (F x)
    · subst v; exact ok x
    simp [flux,ne,e] at nz

#print axioms Split.upper
end
end Split
