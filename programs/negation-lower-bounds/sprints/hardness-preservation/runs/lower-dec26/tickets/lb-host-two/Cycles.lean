import Std
namespace Two.Cycles

/-- Prefix of length t of the sum of the digit columns, in base B. -/
def digitTotal (B : Nat) (col : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => digitTotal B col n + B^n * col n

theorem telescope (B : Nat) (col carry : Nat → Nat) (init : carry 0 = 0)
    (d : Nat) (digits : ∀ i < d, col i + carry i = B * carry (i+1)) :
    digitTotal B col d = B^d * carry d := by
  induction d with
  | zero => simp [digitTotal, init]
  | succ d ih =>
    rw [digitTotal, ih (fun i hi => digits i (by omega)), ← Nat.mul_add,
      Nat.add_comm (carry d), digits d (by omega), ← Nat.mul_assoc, Nat.pow_succ]

/-- One coordinate. Adding an entry charges its unary term
    and its interactions with all the remaining entries. -/
def expanded (t : Int) : List Int → Int
  | [] => t * t
  | x::xs => (x*x - 2*x*t) + 2*x*xs.sum + expanded t xs

theorem expansion (t : Int) (xs : List Int) :
    expanded t xs = (xs.sum - t) * (xs.sum - t) := by
  induction xs with
  | nil => simp [expanded, Int.neg_mul_neg]
  | cons x xs ih =>
    rw [expanded, ih, List.sum_cons]
    have two : 2*x = x+x := by omega
    rw [two]
    simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_comm]
    omega

def total : List (List Int × Int) → Int
  | [] => 0
  | (xs,t)::cs => expanded t xs + total cs

theorem exactColumns (cs : List (List Int × Int)) :
    0 ≤ total cs ∧ (total cs = 0 ↔ ∀ z ∈ cs, z.1.sum = z.2) := by
  induction cs with
  | nil => simp [total]
  | cons z cs ih =>
    rcases z with ⟨xs,t⟩
    have pos : 0 ≤ (xs.sum-t)*(xs.sum-t) := by
      by_cases h : 0 ≤ xs.sum-t
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    have eq : (xs.sum-t)*(xs.sum-t) = 0 ↔ xs.sum = t := by
      rw [Int.mul_eq_zero]
      omega
    rw [total, expansion, List.forall_mem_cons]
    simp only
    rw [← ih.2, ← eq]
    omega

#print axioms telescope
#print axioms expansion
#print axioms exactColumns
end Two.Cycles
