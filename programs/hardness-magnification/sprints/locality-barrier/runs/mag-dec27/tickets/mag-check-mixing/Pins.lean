import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/-!
Upper bound checks. All buckets have their own digits. The input pins
for every candidate member are charged, regardless of the routing tag.
-/
namespace MixingCheck
open Finset

private lemma filt {α : Type*} [Fintype α] [DecidableEq α] (s : Finset α) :
      (univ.filter fun i => i ∈ s) = s := by ext; simp

/-- Three bucket memberships per block, d partitions into parity parts in
each bucket. Recount the raw pins across all physical digit gates. -/
theorem rawPins {I P U D : Type*} [Fintype I] [Fintype P] [Fintype U] [Fintype D]
    [DecidableEq I] [DecidableEq P] [DecidableEq U]
    (wires : U → D → Finset (I × P)) (buckets : I → Finset U) (d : ℕ)
    (three : ∀ i, (buckets i).card = 3)
    (rounds : ∀ u x, #{a | x ∈ wires u a} = if u ∈ buckets x.1 then d else 0) :
    (∑ u, ∑ a, (wires u a).card) = 3 * (Fintype.card I * Fintype.card P) * d := by
  classical
  have count (u : U) : (∑ a, (wires u a).card) =
      ∑ x : I × P, if u ∈ buckets x.1 then d else 0 := by
    have h := sum_card_bipartiteAbove_eq_sum_card_bipartiteBelow
      (s := univ) (t := univ) (fun a x => x ∈ wires u a)
    simp only [bipartiteAbove, bipartiteBelow, filt, rounds] at h
    exact h
  simp_rw [count]
  rw [sum_comm]
  simp only [← sum_filter, filt, sum_const, nsmul_eq_mul, three, card_univ, Fintype.card_prod,
    Nat.cast_id]
  ring

/-- Simultaneous bounds for digit gates, leaf labels and internal labels.
M counts all buckets and Z counts all internal nodes. E is the label width,
b the tag width and w the common list width. C absorbs uniform constants.
The other stages use O(L) gates at O(B) arity. -/
theorem labelPins (B L M Z H E b w s r v d C : ℕ)
    (buckets : M*r ≤ 6*L) (nodes : Z*s ≤ C*M)
    (tag : b ≤ r) (rv : r ≤ v) (part : v ≤ s*r)
    (one : 1 ≤ d) (small : w ≤ B) (label : E ≤ 4*H)
    (width : v*d ≤ C*B) (size : H*s ≤ C*B) (enough : H ≤ v*d) :
    3*(L*B)*d + M*(5*v*d)*b + M*E*(5*v*d+b) + Z*E*(B+w)
      ≤ (3 + 222*C) * (L*B)*d := by
  have tags : M*(5*v*d)*b ≤ 30*C*(L*B)*d := by
    calc
      _ = 5*(M*b)*(v*d) := by ring
      _ ≤ 5*(6*L)*(C*B) := by
        have x := (Nat.mul_le_mul_left M tag).trans buckets
        gcongr
      _ = 30*C*(L*B)*1 := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ one
  have bit : b ≤ v*d := (tag.trans rv).trans (by simpa using Nat.mul_le_mul_left v one)
  have leaf : M*E*(5*v*d+b) ≤ 144*C*(L*B)*d := by
    calc
      _ ≤ M*(4*H)*(5*v*d+v*d) := by gcongr
      _ = 24*M*H*v*d := by ring
      _ ≤ 24*M*H*(s*r)*d := by gcongr
      _ = 24*(M*r)*(H*s)*d := by ring
      _ ≤ 24*(6*L)*(C*B)*d := by gcongr
      _ = _ := by ring
  have internal : Z*E*(B+w) ≤ 48*C*(L*B)*d := by
    calc
      _ ≤ Z*(4*H)*(B+B) := by gcongr
      _ = 8*Z*H*B := by ring
      _ ≤ 8*Z*(v*d)*B := by gcongr
      _ ≤ 8*Z*((s*r)*d)*B := by gcongr
      _ = 8*(Z*s)*r*B*d := by ring
      _ ≤ 8*(C*M)*r*B*d := by gcongr
      _ = 8*C*(M*r)*B*d := by ring
      _ ≤ 8*C*(6*L)*B*d := by gcongr
      _ = _ := by ring
  calc
    _ ≤ 3*(L*B)*d + 30*C*(L*B)*d + 144*C*(L*B)*d + 48*C*(L*B)*d :=
      Nat.add_le_add (Nat.add_le_add (Nat.add_le_add_left tags _) leaf) internal
    _ = _ := by ring

#print axioms MixingCheck.rawPins
#print axioms MixingCheck.labelPins

end MixingCheck
