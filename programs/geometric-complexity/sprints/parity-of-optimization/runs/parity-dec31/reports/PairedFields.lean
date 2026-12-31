import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedFields
open Finset
variable {A Y : Type} [Fintype A]

/-- The auxiliary product coordinates keep the even factor visible
    for every integral trace difference in the real span. -/
theorem check (x y q : A → ℤ) (u : ℤ)
    (h : (∑ j, q j * (x j + y j)) = 2*u) :
    (∑ j, (q j : ZMod 2) * ((x j : ZMod 2) + (y j : ZMod 2))) = 0 := by
  have cast := congrArg (fun z : ℤ => (z : ZMod 2)) h
  simpa [Int.cast_sum,Int.cast_mul,Int.cast_add,show (2:ZMod 2)=0 by decide] using cast

/-- Every nonzero explanation fixes at least d binary fields. -/
theorem fiber (d : ℕ) (S : Finset A) (hd : d ≤ S.card)
    (T : Finset (A → Bool)) (fixed : ∀ f ∈ T, ∀ g ∈ T, ∀ a ∈ S, f a = g a) :
    T.card * 2^d ≤ 2^Fintype.card A := by
  classical
  let enc : ↥T → ↥(Sᶜ : Finset A) → Bool := fun f i => f.val i.val
  have inj : Function.Injective enc := by
    intro f g h
    apply Subtype.ext
    funext i
    by_cases hi : i ∈ S
    · exact fixed f f.property g g.property i hi
    · exact congrFun h ⟨i,mem_compl.mpr hi⟩
  have b := Fintype.card_le_of_injective enc inj
  simp only [Fintype.card_coe,Fintype.card_fun,Fintype.card_bool,card_compl] at b
  have le := card_le_univ S
  refine (Nat.mul_le_mul_right (2^d) b).trans ?_
  rw [← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  omega

theorem table (d : ℕ) (bad : Finset (A → Bool)) (names : Finset Y)
    (ok : Y → (A → Bool) → Prop)
    (supply : ∀ f ∈ bad, ∃ y ∈ names, ok y f)
    (fixed : ∀ y ∈ names, ∃ S : Finset A, d ≤ S.card ∧
      ∀ f g, ok y f → ok y g → ∀ a ∈ S, f a = g a) :
    bad.card * 2^d ≤ names.card * 2^Fintype.card A := by
  classical
  let part (y : Y) := bad.filter (ok y)
  have incl : bad ⊆ names.biUnion part := by
    intro f hf
    obtain ⟨y,hy,h⟩ := supply f hf
    exact mem_biUnion.mpr ⟨y,hy,mem_filter.mpr ⟨hf,h⟩⟩
  have few (y : Y) (hy : y ∈ names) : (part y).card * 2^d ≤ 2^Fintype.card A := by
    obtain ⟨S,hd,h⟩ := fixed y hy
    exact fiber d S hd _ (fun f hf g hg => h f g (mem_filter.mp hf).2 (mem_filter.mp hg).2)
  refine (Nat.mul_le_mul_right _ ((card_le_card incl).trans card_biUnion_le)).trans ?_
  rw [sum_mul]
  simpa using (sum_le_sum few)

theorem mask (p q : ℤ) (hp : p = 0 ∨ p = 1) (hq : q = 0 ∨ q = 1) :
    (0 < 2*(p+q)-3 ↔ p = 1 ∧ q = 1) ∧ 2*(p+q)-3 ≠ 0 := by omega

#print axioms check
#print axioms fiber
#print axioms table
#print axioms mask
end PairedFields
