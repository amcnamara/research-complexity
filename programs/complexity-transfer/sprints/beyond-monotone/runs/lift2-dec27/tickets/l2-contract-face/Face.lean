import Std.Tactic

/-!
Arithmetic consequences of the two independent endpoint promises and
the one-copy monotone implementation on their common data layer.
The rank characterization itself and the size bound are hand proofs.
-/
namespace ContractFace

theorem positive (m k g d a : Nat)
    (size : d + a = 2*m + k)
    (dataWithDesignated : d + 1 ≤ 2*m + 1)
    (auxWithDesignated : a + g ≤ k + g) :
    d = 2*m ∧ a = k := by omega

theorem negative (m k g d a : Nat)
    (size : d + a = 2*m + k + g)
    (missTarget : d < 2*m + 1)
    (auxIndependent : a ≤ k + g) :
    d = 2*m ∧ a = k + g := by omega

theorem exchanges (m doubles missing : Nat)
    (left right : Nat) (a : left = m + doubles)
    (b : right + missing = m) (both : left + right = 2*m) :
    doubles = missing := by omega

def orient (reversed bit : Bool) := if reversed then !bit else bit

-- first is a private pivot, second is the zero-top input
def pick (first second x y : Bool) := (first && x) || (second && y)

/-- At a fixed orientation, recover the asserted data rail and its
    complement from the observed bit and a deletion threshold. -/
theorem recover (m rem : Nat) (rev x : Bool)
    (count : rem + (orient rev x).toNat = 2*m) :
    pick (!rev) rev (orient rev x) (decide (2*m ≤ rem)) = x ∧
    pick (!rev) rev (decide (2*m ≤ rem)) (orient rev x) = !x := by
  cases rev <;> cases x <;> simp [orient, pick, Bool.toNat] at * <;> omega

/-- Both outputs of a fixed two-rail circuit may use the same recovered
    inputs. Selection at the output reverses the endpoint label. -/
theorem whole {ι : Type} (m : Nat) (rev : Bool) (x : ι → Bool)
    (rem : ι → Nat) (count : ∀ i, rem i + (orient rev (x i)).toNat = 2*m)
    (gates : (ι → Bool) → (ι → Bool) → Bool × Bool)
    (label : Bool)
    (rank : gates x (fun i => !(x i)) = (label, !label)) :
    let raw := fun i => orient rev (x i)
    let del := fun i => decide (2*m ≤ rem i)
    let a := fun i => pick (!rev) rev (raw i) (del i)
    let b := fun i => pick (!rev) rev (del i) (raw i)
    let z := gates a b
    pick (!rev) rev z.1 z.2 = orient rev label := by
  dsimp only
  have h := fun i => recover m (rem i) rev (x i) (count i)
  rw [funext (fun i => (h i).1), funext (fun i => (h i).2), rank]
  cases rev <;> cases label <;> rfl

#print axioms positive
#print axioms negative
#print axioms exchanges
#print axioms recover
#print axioms whole
end ContractFace
