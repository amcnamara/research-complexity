import Mathlib.Tactic

/- Width and routing at every NOT budget. No conclusion about the price of
   a positive span test is assumed by the selector identities. -/
namespace LiftThree.AllBudgets

def width (steps k : ℕ) := max 16 (steps / 2^k + 1)

theorem fits {s k g : ℕ} (big : width s k ≤ g) :
    s / g + 1 ≤ 2^k := by
  unfold width at big
  have hg : 0 < g := by omega
  have hi : s / 2^k < g := by omega
  have hs := (Nat.div_lt_iff_lt_mul (by positivity : 0 < 2^k)).mp hi
  rw [Nat.mul_comm] at hs
  exact (Nat.div_lt_iff_lt_mul hg).mpr hs

theorem position {s g lo x N : ℕ} (hg : 0 < g) (hl : lo ≤ x)
    (hu : x ≤ lo+s) (hs : lo+s ≤ N) (hn : g ≤ N) :
    let i := (x-lo)/g
    let start := lo + i*g
    i < s/g + 1 ∧ start ≤ x ∧ start ≤ N ∧
      N ≤ x + (N-start) ∧ x + (N-start) < N+g ∧
      N-g+1 ≤ 2*N-(x+(N-start)) ∧ 2*N-(x+(N-start)) ≤ N := by
  have hi : (x-lo) / g ≤ s/g := Nat.div_le_div_right (by omega)
  have hr := Nat.mod_lt (x-lo) hg
  have hd := Nat.mod_add_div (x-lo) g
  rw [Nat.mul_comm] at hd
  dsimp
  omega

/-- A raw threshold decides exactly the requested label threshold. -/
theorem threshold {g lo x j : ℕ} (hg : 0 < g) (hl : lo ≤ x) :
    lo+j*g ≤ x ↔ j ≤ (x-lo)/g := by
  rw [Nat.le_div_iff_mul_le hg]
  omega

/-- From the unique active parent, only one bit and its complement are needed. -/
theorem digit (q u : ℕ) :
    let m := 2^u
    let i := q / (2*m)
    q / m = 2*i + if (2*i+1)*m ≤ q then 1 else 0 := by
  have hm : 0 < 2^u := by positivity
  dsimp
  rw [Nat.mul_comm 2 (2^u), ← Nat.div_div_eq_div_mul]
  have h := Nat.mod_add_div (q / 2^u) 2
  have hr := Nat.mod_lt (q / 2^u) (by decide : 0 < 2)
  split <;> rename_i test
  · have := (Nat.le_div_iff_mul_le hm).mpr test
    omega
  · have := (Nat.div_lt_iff_lt_mul hm).mpr (lt_of_not_ge test)
    omega

/-- The left and right supports in the new instance are independent.
    Padding can be any fixed subset, even the empty one. -/
theorem padded {X Z Y : Type*} [Zero Z] (A : X → Y) (t : Y) (real : X → Prop)
    (pad : Z → Prop) (zero : pad 0) :
    (∃ x z, real x ∧ pad z ∧ (A x,z) = (t,0)) ↔ ∃ x, real x ∧ A x = t := by
  constructor
  · rintro ⟨x, z, hx, _, eq⟩
    exact ⟨x, hx, congrArg Prod.fst eq⟩
  · rintro ⟨x, hx, rfl⟩
    exact ⟨x, 0, hx, zero, rfl⟩

/-- The two budgets are distinct. Only the larger dimension enters the
    cost of the positive circuit, and even that dimension has small log. -/
theorem log_scale {s k a C L : ℕ} (ha : 16 ≤ a)
    (price : L ≤ C * (max a (width s k) + width s k)) :
    L ≤ (2*C)*(a + s/2^k) := by
  have h : max a (width s k) + width s k ≤ 2 * (a + s/2^k) := by
    have big : a ≤ a + s/2^k := Nat.le_add_right _ _
    have wg : width s k ≤ a + s/2^k := by
      apply max_le (ha.trans big)
      rw [Nat.add_comm a]
      exact Nat.add_le_add_left (by omega) _
    rw [two_mul]
    exact Nat.add_le_add (max_le big wg) wg
  apply price.trans
  rw [Nat.mul_comm 2 C, Nat.mul_assoc]
  exact Nat.mul_le_mul_left C h

/-- Using the dimension of the enlarged array for the selector can overspend. -/
theorem overspend : width 32 0 = 33 ∧ 32 / 33 + 1 = 1 ∧
    1 < (2^33 : ℕ) / 33 + 1 := by decide

#print axioms fits
#print axioms position
#print axioms threshold
#print axioms digit
#print axioms padded
#print axioms log_scale
#print axioms overspend

end LiftThree.AllBudgets
