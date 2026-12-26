import Std

/-!
Rank span along a tree of probe batches. The tree is flattened into
equally weighted paths. One layer holds one batch per active path.
pad by spending zero on paths already stopped.
-/
namespace Scalar.Batches

structure Layer where
  cost : Nat
  drop : Nat

def totalCost (ls : List Layer) := (ls.map Layer.cost).sum
def totalDrop (ls : List Layer) := (ls.map Layer.drop).sum

/-- cost per unit drop at most D/E, after clearing probabilities -/
theorem charge (ls : List Layer) (D E : Nat)
    (step : ∀ x ∈ ls, E*x.cost ≤ D*x.drop) :
    E*totalCost ls ≤ D*totalDrop ls := by
  induction ls with
  | nil => simp [totalCost,totalDrop]
  | cons h t ih =>
    have m := Nat.add_le_add (step h (by simp)) (ih (fun x hx => step x (by simp [hx])))
    simpa [totalCost,totalDrop,Nat.mul_add] using m

theorem span (ls : List Layer) (D E paths reached cut u : Nat)
    (step : ∀ x ∈ ls, E*x.cost ≤ D*x.drop)
    (nonempty : 0 < paths)
    (survive : paths ≤ 2*reached)
    (depth : cut*reached ≤ totalCost ls)
    (limit : totalDrop ls ≤ u*paths) :
    E*cut ≤ 2*D*u := by
  apply Nat.le_of_mul_le_mul_right _ nonempty
  calc
    _ ≤ E*cut*(2*reached) := Nat.mul_le_mul_left _ survive
    _ = 2*(E*(cut*reached)) := by ac_rfl
    _ ≤ 2*(E*totalCost ls) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left E depth)
    _ ≤ 2*(D*totalDrop ls) := Nat.mul_le_mul_left _ (charge ls D E step)
    _ ≤ 2*(D*(u*paths)) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left D limit)
    _ = _ := by ac_rfl

/-- During a quorum round the charge bound is on successful attempts.
Batch counts all attempts in one full round. At most a successes are
possible per path and completing the round drops at least one level. -/
theorem quorum (attempts : List Layer) (a D E paths drop : Nat)
    (step : ∀ x ∈ attempts, E*x.cost ≤ D*x.drop)
    (maxWins : totalDrop attempts ≤ a*paths)
    (progress : paths ≤ drop) :
    E*totalCost attempts ≤ (D*a)*drop := by
  calc
    _ ≤ D*totalDrop attempts := charge attempts D E step
    _ ≤ D*(a*drop) :=
      Nat.mul_le_mul_left D (Nat.le_trans maxWins (Nat.mul_le_mul_left _ progress))
    _ = _ := by rw [Nat.mul_assoc]

/-- Success on all h favoured bits, stopping on the first miss.
With favourable probability a/n the expected cost is work a n h / n^h. -/
def work (a n : Nat) : Nat → Nat
  | 0 => 0
  | h+1 => n^(h+1) + a*work a n h

theorem geometric (a n h : Nat) (ha : a ≤ n) :
    (n-a)*work a n h + n*a^h = n*n^h := by
  induction h with
  | zero => simp [work]
  | succ h ih =>
    calc
      _ = (n-a)*n^(h+1) + a*((n-a)*work a n h + n*a^h) := by
        rw [work, Nat.mul_add, Nat.add_assoc, Nat.mul_add a, Nat.pow_succ a]
        congr 2 <;> ac_rfl
      _ = (n-a+a)*n^(h+1) := by rw [ih,Nat.pow_succ, Nat.add_mul]; congr 1; ac_rfl
      _ = _ := by rw [Nat.sub_add_cancel ha]

#print axioms span
#print axioms quorum
#print axioms geometric
end Scalar.Batches
