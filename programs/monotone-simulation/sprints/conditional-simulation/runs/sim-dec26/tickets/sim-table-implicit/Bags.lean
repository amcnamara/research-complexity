import Std.Tactic

/- A bag test includes the local factors and permission gates.
   Each entry of pay is a chosen Boolean variable owned at this bag.
   Auxiliary variables may be shared but never need to be counted. -/
namespace ImplicitBags
variable {V : Type}
abbrev Asn (V : Type) := V → Bool
abbrev Scope (V : Type) := V → Prop

def Agree (s : Scope V) (x y : Asn V) := ∀ i, s i → x i = y i

structure Bag (V : Type) where
  scope : Scope V
  pay : List V
  test : Asn V → Prop
  owns : ∀ i ∈ pay, scope i
  reads : ∀ x y, Agree scope x y → (test x ↔ test y)

inductive Tree (V : Type)
  | empty
  | join (b : Bag V) (l r : Tree V)
open Tree

def root : Tree V → Scope V
  | empty => fun _ => False
  | join b _ _ => b.scope

def used : Tree V → Scope V
  | empty => fun _ => False
  | join b l r => fun i => b.scope i ∨ used l i ∨ used r i

def payList : Tree V → List V
  | empty => []
  | join b l r => b.pay ++ payList l ++ payList r

def holds : Tree V → Asn V → Prop
  | empty, _ => True
  | join b l r, y => b.test y ∧ holds l y ∧ holds r y

def linked : Tree V → Prop
  | empty => True
  | join b l r =>
    linked l ∧ linked r ∧
    (∀ i, b.scope i → used l i → root l i) ∧
    (∀ i, b.scope i → used r i → root r i) ∧
    (∀ i, used l i → used r i → b.scope i)

def boundary (a b : Scope V) : Scope V := fun i => a i ∧ b i

/- Assignments in each call are independent except on the separator.
   The first argument after the tree is the parent bag scope. -/
def message : Tree V → Scope V → Asn V → Nat → Prop
  | empty, _, _, k => k = 0
  | join b l r, parent, x, k =>
    ∃ y, Agree (boundary parent b.scope) y x ∧ b.test y ∧
      ∃ i j, message l b.scope y i ∧ message r b.scope y j ∧
        b.pay.countP y + i + j = k

theorem payment (t : Tree V) (i : V) (mem : i ∈ payList t) : used t i := by
  induction t with
  | empty => simp [payList] at mem
  | join b l r il ir =>
    simp only [payList, List.mem_append] at mem
    rcases mem with (h | h) | h
    · exact Or.inl (b.owns i h)
    · exact Or.inr (Or.inl (il h))
    · exact Or.inr (Or.inr (ir h))

theorem keepCost (t : Tree V) {x y : Asn V} (a : Agree (used t) x y) :
    (payList t).countP x = (payList t).countP y := by
  apply List.countP_congr
  intro i hi
  rw [a i (payment t i hi)]

theorem keepTests (t : Tree V) {x y : Asn V} (a : Agree (used t) x y)
    (ok : holds t x) : holds t y := by
  induction t with
  | empty => trivial
  | join b l r il ir =>
    exact ⟨(b.reads x y (fun i hi => a i (Or.inl hi))).mp ok.1,
      il (fun i hi => a i (Or.inr (Or.inl hi))) ok.2.1,
      ir (fun i hi => a i (Or.inr (Or.inr hi))) ok.2.2⟩

theorem glue (b : Bag V) (l r : Tree V) (link : linked (join b l r))
    {a u v : Asn V}
    (left : Agree (boundary b.scope (root l)) u a)
    (right : Agree (boundary b.scope (root r)) v a) :
    ∃ y, Agree b.scope a y ∧ Agree (used l) u y ∧ Agree (used r) v y := by
  classical
  obtain ⟨_, _, hl, hr, both⟩ := link
  refine ⟨fun i => if used l i then u i else if used r i then v i else a i, ?_, ?_, ?_⟩
  · intro i hi
    dsimp only
    by_cases h : used l i
    · rw [if_pos h]
      exact (left i ⟨hi, hl i hi h⟩).symm
    rw [if_neg h]
    by_cases e : used r i
    · rw [if_pos e]
      exact (right i ⟨hi, hr i hi e⟩).symm
    rw [if_neg e]
  · intro i h
    dsimp only
    rw [if_pos h]
  · intro i hi
    dsimp only
    by_cases h : used l i
    · rw [if_pos h]
      have hb := both i h hi
      exact (right i ⟨hb, hr i hb hi⟩).trans (left i ⟨hb, hl i hb h⟩).symm
    rw [if_neg h, if_pos hi]

theorem correct (t : Tree V) (link : linked t) (parent : Scope V) (x : Asn V) (k : Nat) :
    message t parent x k ↔
      ∃ y, Agree (boundary parent (root t)) y x ∧ holds t y ∧
        (payList t).countP y = k := by
  induction t generalizing parent x k with
  | empty =>
    constructor
    · intro h
      exact ⟨x, fun _ _ => rfl, trivial, h.symm⟩
    · rintro ⟨y, _, _, e⟩
      exact e.symm
  | join b l r il ir =>
    constructor
    · rintro ⟨a, top, test, i, j, ml, mr, pay⟩
      obtain ⟨u, left, hu, cu⟩ := (il link.1 _ _ _).mp ml
      obtain ⟨v, right, hv, cv⟩ := (ir link.2.1 _ _ _).mp mr
      obtain ⟨y, ay, uy, vy⟩ := glue b l r link left right
      refine ⟨y, fun d h => (ay d h.2).symm.trans (top d h),
        ⟨(b.reads a y ay).mp test, keepTests l uy hu, keepTests r vy hv⟩, ?_⟩
      have cost : b.pay.countP a = b.pay.countP y := by
        apply List.countP_congr
        intro d h
        rw [ay d (b.owns d h)]
      rw [payList, List.countP_append, List.countP_append, ← cost,
        ← keepCost l uy, ← keepCost r vy, cu, cv]
      exact pay
    · rintro ⟨y, top, ok, cost⟩
      refine ⟨y, top, ok.1, (payList l).countP y, (payList r).countP y, ?_, ?_, ?_⟩
      · exact (il link.1 _ _ _).mpr ⟨y, fun _ _ => rfl, ok.2.1, rfl⟩
      · exact (ir link.2.1 _ _ _).mpr ⟨y, fun _ _ => rfl, ok.2.2, rfl⟩
      · rwa [payList, List.countP_append, List.countP_append] at cost

theorem rootCount (t : Tree V) (link : linked t) (choices : List V)
    (once : (payList t).Perm choices) (x : Asn V) (outside w : Nat) :
    (∃ k, message t (fun _ => False) x k ∧ w ≤ outside + k) ↔
      ∃ y, holds t y ∧ w ≤ outside + choices.countP y := by
  constructor
  · rintro ⟨k, m, hw⟩
    obtain ⟨y, _, ok, count⟩ := (correct t link _ _ _).mp m
    rw [List.Perm.countP_eq _ once] at count
    exact ⟨y, ok, by omega⟩
  · rintro ⟨y, ok, hw⟩
    refine ⟨choices.countP y, (correct t link _ _ _).mpr ?_, hw⟩
    exact ⟨y, fun _ h => False.elim h.1, ok, List.Perm.countP_eq _ once⟩

#print axioms glue
#print axioms correct
#print axioms rootCount
end ImplicitBags
