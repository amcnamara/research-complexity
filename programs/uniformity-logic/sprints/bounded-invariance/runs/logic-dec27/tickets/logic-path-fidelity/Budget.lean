/- Relative error with a centered Boolean table and complete integer batches. -/
import Std
namespace Fidelity
variable {X : Type}

def sum (xs : List X) (f : X → Int) := (xs.map f).sum

private theorem reorder (xs ys : List Int) (p : xs.Perm ys) : xs.sum = ys.sum := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ ih jh => exact Eq.trans ih jh

def z (t m : Int) (v : Bool) := if v then t-m else -m

private theorem edge (t m : Int) (a b : Bool) :
    t*t * ((a != b).toNat : Int) =
      z t m a * z t m a + z t m b * z t m b - 2 * (z t m a * z t m b) := by
  cases a <;> cases b <;>
    simp [z, Int.mul_sub, Int.sub_mul, Int.neg_mul, Int.mul_neg, Int.mul_comm] <;> omega

private theorem expansion (xs : List X) (σ : X → X) (f : X → Bool) (t m : Int) :
    t*t * sum xs (fun x => ((f x != f (σ x)).toNat : Int)) =
      sum xs (fun x => z t m (f x) * z t m (f x)) +
      sum xs (fun x => z t m (f (σ x)) * z t m (f (σ x))) -
      2 * sum xs (fun x => z t m (f x) * z t m (f (σ x))) := by
  induction xs with
  | nil => simp [sum]
  | cons x xs ih =>
    have h := edge t m (f x) (f (σ x))
    simp only [sum, List.map_cons, List.sum_cons, Int.mul_add] at *
    omega

/-- One orbit, scaled by t. Set m to its number of ones to center the vector. -/
theorem energy (xs : List X) (σ : X → X) (f : X → Bool) (t m : Int)
    (p : (xs.map σ).Perm xs) :
    t*t * sum xs (fun x => ((f x != f (σ x)).toNat : Int)) =
      2 * (sum xs (fun x => z t m (f x) * z t m (f x)) -
           sum xs (fun x => z t m (f x) * z t m (f (σ x)))) := by
  let sq := fun x => z t m (f x) * z t m (f x)
  have e : sum xs (fun x => sq (σ x)) = sum xs sq := by
    simpa [sum, List.map_map, Function.comp_def] using reorder _ _ (p.map sq)
  have h := expansion xs σ f t m
  unfold sq at e
  omega

structure Batch where
  slots : Nat
  hits : Nat
  loss : Nat

/-- D/H is the reference fraction and loss/K is the error budget in slots. -/
def Valid (K D H : Nat) (b : Batch) :=
  K*H*b.hits ≤ D*K*b.slots + D*b.loss ∧
  D*K*b.slots ≤ K*H*b.hits + D*b.loss

def merge (a b : Batch) : Batch :=
  ⟨a.slots+b.slots, a.hits+b.hits, a.loss+b.loss⟩

theorem combine (K D H : Nat) (a b : Batch)
    (ha : Valid K D H a) (hb : Valid K D H b) : Valid K D H (merge a b) := by
  simp only [Valid, merge, Nat.mul_add] at *
  constructor <;> omega

def pack : List Batch → Batch
  | [] => ⟨0, 0, 0⟩
  | a :: xs => merge a (pack xs)

/-- Charge a partial block of L self-pairs without any division by D. -/
theorem residual (K D H L : Nat) (xs : List Batch)
    (ok : ∀ b ∈ xs, Valid K D H b) :
    Valid K D H (merge (pack xs) ⟨L, 0, K*L⟩) := by
  apply combine
  · induction xs with
    | nil => simp [pack, Valid]
    | cons x xs ih =>
      exact combine _ _ _ _ _ (ok x List.mem_cons_self)
        (ih fun b hb => ok b (List.mem_cons_of_mem x hb))
  · simp [Valid, Nat.mul_assoc]

/-- A strict overall budget gives precisely the right zero set. -/
theorem zero_iff (K D H : Nat) (b : Batch)
    (hK : 0 < K) (hH : 0 < H) (strict : b.loss < K*b.slots)
    (ok : Valid K D H b) : b.hits = 0 ↔ D = 0 := by
  constructor
  · intro hz
    have h := ok.2
    rw [hz, Nat.mul_zero, Nat.zero_add, Nat.mul_assoc D K b.slots] at h
    by_cases ne : D = 0
    · exact ne
    exfalso
    exact Nat.not_le_of_gt (Nat.mul_lt_mul_of_pos_left strict (Nat.pos_of_ne_zero ne)) h
  · intro hz
    have h := ok.1
    rw [hz] at h
    have m : K*H*b.hits = 0 := by simpa using h
    by_cases ne : b.hits = 0
    · exact ne
    have hpos := Nat.mul_pos (Nat.mul_pos hK hH) (Nat.pos_of_ne_zero ne)
    omega

#print axioms energy
#print axioms combine
#print axioms residual
#print axioms zero_iff
end Fidelity
