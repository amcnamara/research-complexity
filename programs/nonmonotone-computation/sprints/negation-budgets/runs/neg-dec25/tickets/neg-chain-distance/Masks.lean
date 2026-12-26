import Std

/-! Direct mixed-mask elimination for the conjunction of a positive CNF
    and a positive DNF. The label sets may intersect arbitrarily. -/

namespace GuardMasks

abbrev Word (K : Type) := K → Prop
variable {K I J : Type}
def sub (x y : Word K) := ∀ k, x k → y k

variable (clause : I → Word K) (term : J → Word K)
def cnf (x : Word K) := ∀ i, ∃ k, clause i k ∧ x k
def dnf (x : Word K) := ∃ j, sub (term j) x

def erase (x : Word K) (i : I) : Word K := fun k => x k ∧ ¬ clause i k
def insert (x : Word K) (j : J) : Word K := fun k => x k ∨ term j k

variable (A B : Word K → Prop)
def value (x : Word K) := A x ∨ (B x ∧ ¬(cnf clause x ∧ dnf term x))
def positive (x : Word K) :=
  (B x ∧ ∀ j, A (insert term x j)) ∨ ∃ i, B (erase clause x i)

theorem mixed (ord : ∀ x, A x → B x)
    (mono : ∀ x y, sub x y → value clause term A B x → value clause term A B y)
    (x : Word K) :
    value clause term A B x ↔ positive clause term A B x := by
  constructor
  · intro good
    have hB : B x := good.elim (ord x) And.left
    by_cases hc : cnf clause x
    · left
      refine ⟨hB, ?_⟩
      intro j
      have hi : sub x (insert term x j) := fun k h => Or.inl h
      rcases mono x _ hi good with h | ⟨_,low⟩
      · exact h
      · exfalso
        apply low
        refine ⟨?_, j, fun k h => Or.inr h⟩
        intro i
        obtain ⟨k, hk, h⟩ := hc i
        exact ⟨k, hk, hi k h⟩
    · right
      unfold cnf at hc
      obtain ⟨i, miss⟩ := Classical.not_forall.mp hc
      have same : erase clause x i = x := by
        funext k
        exact propext ⟨And.left, fun h => ⟨h, fun lit => miss ⟨k, lit, h⟩⟩⟩
      exact ⟨i, same.symm ▸ hB⟩
  · rintro (⟨hb, tests⟩ | ⟨i, hb⟩)
    · by_cases hd : dnf term x
      · obtain ⟨j, hj⟩ := hd
        have same : insert term x j = x := by
          funext k
          exact propext ⟨fun h => h.elim id (hj k), Or.inl⟩
        exact Or.inl (same ▸ tests j)
      · exact Or.inr ⟨hb, fun high => hd high.2⟩
    · apply mono (erase clause x i) x (fun k h => h.1)
      right
      refine ⟨hb, ?_⟩
      intro high
      obtain ⟨k, h, present⟩ := high.1 i
      exact present.2 h

theorem cost (p q s : Nat) (hs : 1 ≤ s) :
    (p+q+1)*(s-1)+p+q+1 = (p+q+1)*s := by
  have e : s-1+1 = s := Nat.sub_add_cancel hs
  conv => rhs; rw [← e, Nat.mul_add, Nat.mul_one]
  omega

end GuardMasks

#print axioms GuardMasks.mixed
#print axioms GuardMasks.cost
