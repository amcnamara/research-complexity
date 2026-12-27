import Offsets
import Mathlib.Data.List.Range
import Mathlib.Data.List.Nodup

/-! Table wire order and inventory for the one-run construction. -/

namespace Slack.Scan
open Finset

def block (b j : ℕ) := List.range' (b*j) b
def sibling (j : ℕ) := if j%2 = 0 then j+1 else j-1

theorem member {b j a : ℕ} : a ∈ block b j ↔ b*j ≤ a ∧ a < b*j+b := by
  simp only [block, List.mem_range', one_mul]
  constructor
  · rintro ⟨u, hu, rfl⟩
    omega
  exact fun h => ⟨a-b*j, by omega, by omega⟩

theorem merge (b j : ℕ) :
    (block b j).Disjoint (block b (sibling j)) ∧
    ∀ a, a ∈ block b j ∨ a ∈ block b (sibling j) ↔ a ∈ block (b*2) (j/2) := by
  have aux (q : ℕ) :
      (block b (2*q)).Disjoint (block b (2*q+1)) ∧
      ∀ a, a ∈ block b (2*q) ∨ a ∈ block b (2*q+1) ↔ a ∈ block (b*2) q := by
    constructor
    · intro a ha hb
      rw [member] at ha hb
      rw [Nat.mul_add, Nat.mul_one] at hb
      omega
    intro a
    rw [member, member, member, Nat.mul_add, Nat.mul_one, Nat.mul_assoc]
    omega
  by_cases h : j%2 = 0
  · have eq : j = 2*(j/2) := by omega
    have other : sibling j = 2*(j/2)+1 := by rw [sibling, if_pos h]; omega
    rw [other]
    exact ⟨by simpa only [← eq] using (aux (j/2)).1,
      fun a => by simpa only [← eq] using (aux (j/2)).2 a⟩
  have eq : j = 2*(j/2)+1 := by omega
  have other : sibling j = 2*(j/2) := by rw [sibling, if_neg h]; omega
  rw [other]
  exact ⟨by simpa only [← eq] using (aux (j/2)).1.symm,
    fun a => by simpa only [← eq, or_comm] using (aux (j/2)).2 a⟩

/-- The address here indexes a trace. At scale k the gate needs only
i / 2^k, which it replaces by half that value after the block. -/
def order (i : ℕ) : ℕ → List ℕ
  | 0 => [i]
  | k+1 => order i k ++ block (2^k) (sibling (i/2^k))

theorem invariant (i k : ℕ) :
    (order i k).head? = some i ∧ (order i k).Nodup ∧
    ∀ a, a ∈ order i k ↔ a ∈ block (2^k) (i/2^k) := by
  induction k with
  | zero => simp [order, block]
  | succ k ih =>
    obtain ⟨nd, halves⟩ := merge (2^k) (i/2^k)
    rw [order, List.head?_append, ih.1, List.nodup_append]
    refine ⟨rfl, ⟨ih.2.1, List.nodup_range', ?_⟩, ?_⟩
    · exact fun {a} h => nd ((ih.2.2 a).mp h)
    intro a
    rw [List.mem_append, ih.2.2 a, halves a, pow_succ, Nat.div_div_eq_div_mul]

theorem exact_table (n i : ℕ) (V : ℕ → Bool) (flag : Bool) (hi : i < 2^n) :
    (order i n).Perm (List.range (2^n)) ∧
    ((order i n).head?.map fun j => flag && V j) = some (flag && V i) := by
  obtain ⟨head,nd,all⟩ := invariant i n
  rw [head, List.perm_ext_iff_of_nodup nd List.nodup_range]
  simp [all, member, Nat.div_eq_of_lt hi]

theorem per_scale {e n i : ℕ} (he : e < n) (hi : i < 2^n) :
    i / 2^e < 2^(n-e) ∧ i / 2^e / 2 = i / 2^(e+1) ∧
    2^e * (2 * 2^(n-e)) = 2 * 2^n := by
  have hp := Nat.pow_sub_mul_pow 2 he.le
  rw [Nat.div_lt_iff_lt_mul (Nat.two_pow_pos e), hp, Nat.div_div_eq_div_mul, pow_succ]
  exact ⟨hi, rfl, by rw [← hp]; ring⟩

theorem inventory (n : ℕ) :
    (∑ k ∈ range n, (2*2^k+2*2^(k+1))) + 2*2^n +
    (∑ k ∈ range n, 2^k * (2 * 2^(n-k))) + 2 + 4 = (2*n+8)*2^n := by
  have pre : (∑ k ∈ range n, (2*2^k+2*2^(k+1))) + 6 = 6*2^n := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, pow_succ]
      omega
  have tab : (∑ k ∈ range n, 2^k * (2 * 2^(n-k))) = n * (2*2^n) := by
    rw [← show (∑ _k ∈ range n, 2*2^n) = n * (2*2^n) by simp]
    exact sum_congr rfl fun k hk =>
      (per_scale (mem_range.mp hk) (Nat.two_pow_pos n)).2.2
  rw [tab]
  linarith

#print axioms exact_table
#print axioms inventory
end Slack.Scan
