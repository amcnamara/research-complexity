import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

namespace ResidualGame

/-- Four cells of two partitions, with each marginal in [4/9,5/9]. -/
theorem oppositeCells (a b c e m : ℕ) (total : a+b+c+e = 8*m)
    (lo₁ : 32*m ≤ 9*(a+b)) (hi₁ : 9*(a+b) ≤ 40*m)
    (lo₂ : 32*m ≤ 9*(a+c)) (hi₂ : 9*(a+c) ≤ 40*m) :
    (10*m ≤ 9*a ∧ 10*m ≤ 9*e) ∨ (10*m ≤ 9*b ∧ 10*m ≤ 9*c) := by
  omega

theorem terminals (m a s : ℕ) (cap : s ≤ m + 7*a) (large : 10*m ≤ 9*s) :
    m ≤ 63*a := by omega

theorem junction (J K eq : Prop) :
    (∃ u t : Bool, u ≠ t ∧ (u = true → J) ∧ (t = true → K ∧ eq)) ↔
    J ∨ (K ∧ eq) := by
  constructor
  · rintro ⟨u,t,h,a,b⟩
    cases u <;> cases t <;> simp_all
  · rintro (j|m)
    · exact ⟨true,false,by simp [j]⟩
    · exact ⟨false,true,by simp [m]⟩

/-- Each gate partition may have its own orientation on the common paths. -/
theorem hits {X A B : Type*} (s t : X → X → Bool) (p : X → A) (q : X → B)
    (avoid : ∀ i j, i ≠ j → s i j = t i j)
    (first : ∀ i j, p i = p j → s i j = s i i ∨ s i j = s j j)
    (second : ∀ i j, q i = q j → t i j = t i i ∨ t i j = t j j) :
    Function.Injective (fun x : {i // s i i = true ∧ t i i = false} =>
      (p x.val, q x.val)) := by
  rintro ⟨i, hi, li⟩ ⟨j, hj, lj⟩ eq
  have e : (p i, q i) = (p j, q j) := eq
  apply Subtype.ext
  change i = j
  by_contra ne
  have a := first i j (congrArg Prod.fst e)
  have b := second i j (congrArg Prod.snd e)
  rw [hi, hj, avoid i j ne] at a
  rw [li, lj] at b
  exact Bool.noConfusion ((b.elim id id).symm.trans (a.elim id id))

/-- Number of hits of one joint record on the free part of a layout. -/
theorem unique {X A : Type*} (h : X → A) (inj : Function.Injective h)
    (a : A) (s : Finset X) (same : ∀ i ∈ s, h i = a) : s.card ≤ 1 := by
  apply Finset.card_le_one.mpr
  intro i hi j hj
  exact inj ((same i hi).trans (same j hj).symm)

#print axioms oppositeCells
#print axioms terminals
#print axioms junction
#print axioms hits
#print axioms unique

end ResidualGame
