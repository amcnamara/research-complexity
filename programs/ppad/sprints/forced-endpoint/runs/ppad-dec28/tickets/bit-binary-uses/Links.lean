import Mathlib.Tactic.Ring

namespace TwoUses

def width (L i : Nat) := 2*i*(L+1-i)

theorem slack (L i : Nat) (hi : 1 ≤ i) (hl : i ≤ L) :
    width L (i-1) + width L (i+1) + 4 = 2*width L i := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le hi
  obtain ⟨w,rfl⟩ := Nat.exists_eq_add_of_le hl
  simp only [width,show 1+j-1=j by omega,show 1+j+w+1-j=w+2 by omega,
    show 1+j+w+1-(1+j+1)=w by omega,show 1+j+w+1-(1+j)=w+1 by omega]
  ring

/-- For a sending level of width a and a receiving one of width b, the
    cyclic copies use the first min(a,b) indices. If b is larger, its extra
    outputs also use the highest b-a indices. One-based indexing. -/
def load (a b h : Nat) :=
  if h ≤ min a b then
    if a < b ∧ a-(b-a) < h then 2 else 1
  else 0

theorem loads {a b c h : Nat} (eq : b+c+4 = 2*a) :
    b-a ≤ a ∧ c-a ≤ a ∧ load a b h + load a c h ≤ 2 := by
  unfold load
  split_ifs <;> omega

/-- One core link, with the test on its first forward row. -/
def Core (p : Nat) (prev : Bool) (x y : Nat → Bool) :=
  y 1 = (x 1 && prev) ∧ x p = y 1 ∧
  ∀ i, 1 ≤ i → i < p → x i = y (i+1) ∧ y (i+1) = x (i+1)

theorem forceCore {p : Nat} (hp : 1 ≤ p) (prev : Bool) (x y : Nat → Bool) :
    Core p prev x y ↔
      (x 1 = true → prev = true) ∧
      ∀ i, 1 ≤ i → i ≤ p → x i = x 1 ∧ y i = x 1 := by
  constructor
  · rintro ⟨test,wrap,links⟩
    have equal : ∀ i, 1 ≤ i → i ≤ p → x i = x 1 := by
      intro i lo
      induction lo with
      | refl => exact fun _ => rfl
      | @step i hi ih =>
        intro bound
        have link := links i hi (by omega)
        exact (link.1.trans link.2).symm.trans (ih (by omega))
    have first : y 1 = x 1 := wrap.symm.trans (equal p hp le_rfl)
    constructor
    · intro h
      rw [first,h] at test
      simpa using test.symm
    intro i lo hi
    refine ⟨equal i lo hi,?_⟩
    cases i with
    | zero => omega
    | succ i =>
      by_cases z : i = 0
      · simpa [z] using first
      exact (links i (by omega) (by omega)).2.trans (equal _ lo hi)
  · rintro ⟨test,eq⟩
    have h := eq 1 le_rfl hp
    refine ⟨?_,(eq p hp le_rfl).1.trans h.2.symm,?_⟩
    · rw [h.2]
      cases u : x 1 with
      | false => rfl
      | true => simp [test u]
    intro i lo lt
    have a := eq i lo (by omega)
    have b := eq (i+1) (by omega) lt
    exact ⟨a.1.trans b.2.symm,b.2.trans b.1.symm⟩

/-- An oversize side has no additional freedom. -/
theorem forceExtras {p e : Nat} (he : e ≤ p) (x y : Nat → Bool) (v : Bool)
    (core : ∀ i, 1 ≤ i → i ≤ p → x i = v)
    (copies : ∀ j, 1 ≤ j → j ≤ e → y (p+j) = x (p-e+j)) :
    ∀ i, p < i → i ≤ p+e → y i = v := by
  intro i lo hi
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_lt lo)
  exact (copies j (by omega) (by omega)).trans (core _ (by omega) (by omega))

/-- A forward and a backward tap, respectively one threshold earlier
    and later, fix both ends. The spare bits have already vanished. -/
theorem taps (u d : Nat) (hd : 1 ≤ d) :
    (decide (d-1 ≤ u) ^^ false) = decide (d ≤ u+1) ∧
    (decide (d+1 ≤ u+1) ^^ false) = decide (d ≤ u) := by
  simp [show d-1 ≤ u ↔ d ≤ u+1 by omega]

theorem guardLaw (s t s' t' f : Bool) :
    (s' = f ∧ t' = s ∧ s = (s' && !t') ∧ t = false) ↔
    (f = false ∧ s = false ∧ t = false ∧ s' = false ∧ t' = false) := by
  revert s t s' t' f
  decide

theorem cut (k u : Nat) (short : Bool) :
    (u < 2*k+1 ∧ (short && decide (k+1 ≤ u)) = false) ↔
      u < if short then k+1 else 2*k+1 := by
  cases short <;> simp
  omega

theorem opposite (k : Nat) (pos : 1 ≤ k) :
    decide (k+2 ≤ 2*k+1) ≠ decide (k+2 ≤ k+1) := by
  simp [show k+2 ≤ 2*k+1 by omega]

#print axioms slack
#print axioms loads
#print axioms forceCore
#print axioms forceExtras
#print axioms taps
#print axioms guardLaw
#print axioms cut
#print axioms opposite
end TwoUses
