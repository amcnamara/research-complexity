import Mathlib.Data.Nat.ChineseRemainder
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Fin

open scoped Function
open Nat

namespace Bundles

theorem preimage (p v a : ℕ) (hp : p ≠ 0) (hc : p.Coprime v) :
    ∃ t, v*t ≡ a [MOD p] := by
  have pos : 0 < p := Nat.pos_of_ne_zero hp
  let f : Fin p → Fin p := fun x => ⟨v*x.val%p, Nat.mod_lt _ pos⟩
  have hinj : Function.Injective f := by
    intro x y h
    have he : v*x.val ≡ v*y.val [MOD p] := congrArg Fin.val h
    have hm := Nat.ModEq.cancel_left_of_coprime hc he
    unfold Nat.ModEq at hm
    rw [Nat.mod_eq_of_lt x.isLt, Nat.mod_eq_of_lt y.isLt] at hm
    exact Fin.ext hm
  obtain ⟨x,h⟩ := (Finite.injective_iff_surjective.mp hinj) ⟨a%p,Nat.mod_lt _ pos⟩
  exact ⟨x.val,congrArg Fin.val h⟩

/-- A repeated nonuniform move can hit all prescribed residues.
    The target is the required change, with its sign chosen before this lemma. -/
theorem steer {ι : Type} (t : Finset ι) (p v a : ι → ℕ)
    (hp : ∀ i ∈ t, p i ≠ 0)
    (pair : Set.Pairwise t (Nat.Coprime on p))
    (unit : ∀ i ∈ t, (p i).Coprime (v i)) :
    ∃ n < ∏ i ∈ t, p i, ∀ i ∈ t, v i*n ≡ a i [MOD p i] := by
  classical
  have h : ∀ i, ∃ x, i ∈ t → v i*x ≡ a i [MOD p i] := by
    intro i
    by_cases hmem : i ∈ t
    · obtain ⟨x,hx⟩ := preimage (p i) (v i) (a i) (hp i hmem) (unit i hmem)
      exact ⟨x, fun _ => hx⟩
    · exact ⟨0, fun hh => False.elim (hmem hh)⟩
  choose r hr using h
  let n := Nat.chineseRemainderOfFinset r p t hp pair
  exact ⟨n.val, Nat.chineseRemainderOfFinset_lt_prod r p hp pair,
    fun i hi => ((n.property i hi).mul_left _).trans (hr i hi)⟩

theorem close_cycle (p v d : ℕ) (unit : p.Coprime v)
    (close : v*d ≡ 0 [MOD p]) : p ∣ d := by
  have h : v*d ≡ v*0 [MOD p] := by simpa using close
  exact Nat.modEq_zero_iff_dvd.mp (Nat.ModEq.cancel_left_of_coprime unit h)

theorem hold (u x y z v W K : ℕ) (bound : K ≤ W)
    (change : x ≤ u+K ∧ u ≤ x+K) (update : y ≤ x+K ∧ x ≤ y+K)
    (error : z ≤ y+W ∧ y ≤ z+W) (toCenter : v = u) :
    z ≤ v+4*W ∧ v ≤ z+4*W := by omega

#print axioms preimage
#print axioms steer
#print axioms close_cycle
#print axioms hold
end Bundles
