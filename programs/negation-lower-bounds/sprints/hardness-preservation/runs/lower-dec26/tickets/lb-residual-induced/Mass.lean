import Ranks
import Peel

/- Give each edge to its tail. The total charged load equals the number of
   edges and its restriction to a set dominates that set's induced count.
   Pass to a decreasing order and bound the charge by a prefix envelope. -/
namespace EdgeMass
open RankSlot
variable {X : Type}

def unit (v : X) [DecidableEq X] (y : X) := if y = v then 1 else 0
def load [DecidableEq X] : Induced.Graph X → X → Nat
  | [] => fun _ => 0
  | e :: es => fun y => unit e.1 y + load es y

private theorem loaded [DecidableEq X] (o : Nat → X) (w : Word X) (v : X)
    (l : X → Nat) (m : Nat) (nodup : (initial o m).Nodup) :
    weight o (fun i => unit v (o i) + l (o i)) w m =
    weight o (fun i => l (o i)) w m + (if v ∈ initial o m then (w v).toNat else 0) := by
  induction m with
  | zero => simp [weight, initial]
  | succ m ih =>
    rw [initial, List.Nodup, List.pairwise_append] at nodup
    have ne : o m ∉ initial o m := fun h => nodup.2.2 _ h _ (by simp) rfl
    rw [weight, weight, ih nodup.1, initial]
    by_cases eq : o m = v
    · subst v
      simp [ne, unit, Nat.add_mul, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]
    have neq := Ne.symm eq
    simp [unit, eq, neq, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc]

private theorem empty (o : Nat → X) (w : Word X) (m : Nat) :
    weight o (fun _ => 0) w m = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => simp [weight, ih]

theorem charge [DecidableEq X] (o : Nat → X) (g : Induced.Graph X)
    (w : Word X) (m : Nat) (nodup : (initial o m).Nodup)
    (cover : ∀ e ∈ g, e.1 ∈ initial o m) :
    Induced.edges w g ≤ weight o (fun i => load g (o i)) w m ∧
    weight o (fun i => load g (o i)) (fun _ => true) m = g.length := by
  induction g with
  | nil => simp [load, empty, Induced.edges]
  | cons e es ih =>
    have mem := cover e (by simp)
    obtain ⟨le, eq⟩ := ih fun a ha => cover a (by simp [ha])
    simp only [load, loaded o _ e.1 (load es) m nodup, if_pos mem, eq, List.length_cons]
    refine ⟨?_,by simp⟩
    unfold Induced.edges at *
    cases h : w e.1 <;> cases k : w e.2 <;> simp [Induced.inside, h, k] <;> omega

private theorem full (o : Nat → X) (m : Nat) :
    cnt o (fun _ => true) m = m := by
  induction m with
  | zero => rfl
  | succ m ih =>
    unfold cnt hits at *
    simp [initial, ih]

/-- If every long prefix has density at most p/q, the first s ranks
    contribute at most s times the largest load to the error. -/
theorem envelope (o : Nat → X) (w : Word X) (a : Nat → Nat) (p q s m : Nat)
    (dec : ∀ i, i < m → a (i+1) ≤ a i) (last : a m = 0)
    (few : ∀ d, s ≤ d → d ≤ m → q * cnt o w d ≤ p * d) :
    q * weight o a w m ≤ p * weight o a (fun _ => true) m + a 0 * (q*s) := by
  let all : Word X := fun _ => true
  have bound : ∀ d, d ≤ m → q * cnt o w d ≤ p * cnt o all d + q*s := by
    intro d hd
    rw [show cnt o all d = d from full o d]
    by_cases big : s ≤ d
    · exact Nat.le_trans (few d big hd) (Nat.le_add_right _ _)
    have small : cnt o w d ≤ d :=
      Nat.le_trans (includeHits w (fun _ => true) (initial o d) (by simp)) (Nat.le_of_eq (full o d))
    exact Nat.le_trans (Nat.mul_le_mul_left q (show cnt o w d ≤ s by omega)) (Nat.le_add_left _ _)
  have aux : ∀ i, i ≤ m → q * drops o a w i + a i * (q*s) ≤
      p * drops o a all i + a 0 * (q*s) := by
    intro i
    induction i with
    | zero => simp [drops]
    | succ i ih =>
      intro hi
      have prev := ih (by omega)
      let e := a i - a (i+1)
      have step : q * (e * cnt o w (i+1)) ≤ p * (e * cnt o all (i+1)) + e * (q*s) := by
        rw [Nat.mul_left_comm q, Nat.mul_left_comm p, ← Nat.mul_add]
        exact Nat.mul_le_mul_left e (bound _ hi)
      have part : e * (q*s) + a (i+1) * (q*s) = a i * (q*s) := by
        rw [← Nat.add_mul, Nat.sub_add_cancel (dec i hi)]
      dsimp only [e] at step part
      rw [drops, drops, Nat.mul_add q, Nat.mul_add p]
      omega
  simpa only [telescope o a _ m dec, last, Nat.zero_mul, Nat.add_zero, all] using
    (show q * drops o a w m + a m * (q*s) ≤
      p * drops o a all m + a 0 * (q*s) from aux m (by omega))

#print axioms charge
#print axioms envelope
end EdgeMass
