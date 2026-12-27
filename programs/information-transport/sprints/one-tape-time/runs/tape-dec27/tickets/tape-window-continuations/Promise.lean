import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Ring

open Finset

namespace PrefixPromise

variable {I : Type}

abbrev Word (I : Type) := I → Bool

/-- Switch all positions carrying label l to donor z. For b use
the second half indexed by the source coordinates of the permutation. -/
def switch (lab : I → ℕ) (l : ℕ) (x z : Word I) : Word I :=
  fun i => if lab i = l then z i else x i

def Determines (S : Finset (Word I)) (a b : I → ℕ) : Prop :=
  ∀ x ∈ S, ∀ z ∈ S, ∀ l, (∀ i, a i = l → x i = z i) →
    ∀ i, b i = l → x i = z i

/-- Soundness only at the original prefix and for changes confined
to a single label of the continuation suffices. -/
theorem promise (S : Finset (Word I)) (a b : I → ℕ)
    (ok : Word I → Word I → Prop)
    (paste : ∀ x ∈ S, ∀ z ∈ S, ∀ l, ok (switch a l x z) (switch b l x z))
    (reject : ∀ x ∈ S, ∀ y, ok x y → ∀ l, (∀ i, b i ≠ l → y i = x i) → y = x) :
    Determines S a b := by
  intro x hx z hz l first i second
  have e : switch a l x z = x := by
    funext j
    by_cases h : a j = l
    · simp [switch, h, first j h]
    · simp [switch, h]
  have h := paste x hx z hz l
  rw [e] at h
  have he := reject x hx _ h l (by intro j hj; simp [switch, hj])
  simpa [switch, second] using (congrFun he i).symm

/-- With global soundness every split coordinate itself is fixed. -/
theorem global (S : Finset (Word I)) (a b : I → ℕ)
    (ok : Word I → Word I → Prop)
    (paste : ∀ x ∈ S, ∀ z ∈ S, ∀ l, ok (switch a l x z) (switch b l x z))
    (reject : ∀ x y, ok x y → x = y) (x) (hx : x ∈ S) (z) (hz : z ∈ S)
    (i) (hi : a i ≠ b i) : x i = z i := by
  have e := reject _ _ (paste x hx z hz (b i))
  simpa [switch, hi] using congrFun e i

/-- Any stored set containing all coordinates with source rank
at most destination rank suffices to recover the record class. -/
theorem recover (S : Finset (Word I)) (a b rank : I → ℕ)
    (dep : Determines S a b)
    (T : Finset I) (progress : ∀ i, i ∉ T → ∀ j, a j = b i → rank j < rank i) :
    S.card ≤ 2 ^ T.card := by
  classical
  let project : S → (T → Bool) := fun x i => x.val i.val
  have inj : Function.Injective project := by
    intro x z h
    have eq (n : ℕ) : ∀ i, rank i = n → x.val i = z.val i := by
      induction n using Nat.strong_induction_on with
      | h n ih =>
        intro i hi
        by_cases stored : i ∈ T
        · exact congrFun h (⟨i, stored⟩ : T)
        · apply dep x.val x.property z.val z.property (b i) _ i rfl
          intro j hj
          exact ih (rank j) ((progress i stored j hj).trans_eq hi) j rfl
    exact Subtype.ext (funext fun i => eq (rank i) i rfl)
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective project inj

/-- Reverse the order with any common upper bound on the prefix labels.
This gives the half-split exponent without rounding. -/
theorem two_orders [Fintype I] (S : Finset (Word I)) (a b : I → ℕ)
    (dep : Determines S a b) (bound : ℕ) (cap : ∀ i, a i ≤ bound) :
    S.card ^ 2 * 2 ^ (univ.filter fun i => a i ≠ b i).card ≤
      2 ^ (Fintype.card I + Fintype.card I) := by
  classical
  let T := univ.filter fun i => a i ≤ b i
  let V := univ.filter fun i => b i ≤ a i
  let F := univ.filter fun i => a i ≠ b i
  have t : S.card ≤ 2 ^ T.card := by
    apply recover S a b a dep
    intro i hi j h
    simp [T] at hi
    omega
  have v : S.card ≤ 2 ^ V.card := by
    apply recover S a b (fun i => bound - a i) dep
    intro i hi j h
    simp [V] at hi
    have hj := cap j
    omega
  have full : T ∪ V = univ := by
    ext i
    simp [T, V, le_total]
  have unsplit : T ∩ V = Fᶜ := by
    ext i
    simp [T, V, F, le_antisymm_iff]
  have cards : T.card + V.card + F.card = Fintype.card I + Fintype.card I := by
    have cv := card_union_add_card_inter T V
    rw [full, unsplit, card_compl, card_univ] at cv
    have f := card_le_univ F
    omega
  calc
    _ ≤ (2 ^ T.card * 2 ^ V.card) * 2 ^ F.card := by
      rw [pow_two]
      exact Nat.mul_le_mul_right _ (Nat.mul_le_mul t v)
    _ = _ := by rw [← pow_add, ← pow_add, cards]

#print axioms promise
#print axioms global
#print axioms recover
#print axioms two_orders

end PrefixPromise
