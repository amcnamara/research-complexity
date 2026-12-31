import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

namespace WordOrder

/-- Evaluate the four gradient differences on a vector that is normalised
for the upper tie and tangent to the lower tie. -/
theorem crossing (pp mp pm mm upperPos upperNeg : ℝ)
    (hu : pp - mp = upperPos) (hd : pm - mm = upperNeg)
    (hp : pp - pm = 0) (hm : mp - mm = 0) : upperPos = upperNeg := by
  linarith

/-- If two tested pairs map injectively both to their support pattern
modulo complement and to their outside pattern, bound the size of the batch. -/
theorem batch {E A B : Type*} [Fintype E] [Fintype A] [Fintype B]
    (a : E → A) (b : E → B) (ha : Function.Injective a)
    (hb : Function.Injective b) (n s : ℕ)
    (hs : 1 ≤ s) (hn : s ≤ n)
    (ca : Fintype.card A = 2 ^ (s - 1)) (cb : Fintype.card B = 2 ^ (n - s)) :
    Fintype.card E ≤ 2 ^ ((n - 1) / 2) := by
  have x := Fintype.card_le_of_injective a ha
  have y := Fintype.card_le_of_injective b hb
  rw [ca] at x
  rw [cb] at y
  rcases le_total (s - 1) (n - s) with h|h
  · exact x.trans (Nat.pow_le_pow_right (by decide) (by omega))
  · exact y.trans (Nat.pow_le_pow_right (by decide) (by omega))

/-- Deleting one witness per conflict leaves an independent subset.
Only conflicts contained in the chosen sample need be listed. -/
theorem sample {V I : Type*} [DecidableEq V]
    (vertices : Finset V) (conflicts : Finset I) (witness : I → V)
    (bound : ℕ)
    (remaining : (vertices \ conflicts.image witness).card ≤ bound) :
    vertices.card ≤ bound + conflicts.card := by
  have a := Finset.card_le_card_of_injOn
    (s := vertices ∩ conflicts.image witness) (t := conflicts.image witness)
    (fun x => x) (fun x hx => (Finset.mem_inter.mp hx).2) (fun _ _ _ _ h => h)
  have b : (vertices ∩ conflicts.image witness).card ≤ conflicts.card :=
    a.trans Finset.card_image_le
  have eq := Finset.card_sdiff_add_card_inter vertices (conflicts.image witness)
  omega

#print axioms crossing
#print axioms batch
#print axioms sample
end WordOrder
