import Std.Tactic

/- Capacities and the two cases of the inductive charge in tree.md. -/
namespace Charge

def step (a b c : Nat) : Nat := a + b + c - 1

theorem capacity (d a b c : Nat) (ha : a ≤ d) (hb : b ≤ d) (hc : c ≤ 1) :
    step a b c ≤ 2 * d := by unfold step; omega

theorem passes (a b c : Nat) (two : 2 ≤ a + b + c) :
    1 ≤ step a b c := by unfold step; omega

/-- 'x,y,z' are lower scores, 'a,b,c' upper scores. The three child sets
    have sizes 'i,j,k'. A covered parent label needs two children at zero base. -/
theorem charge (x y z a b c i j k r : Nat)
    (ha : x + i ≤ a) (hb : y + j ≤ b) (hc : z + k ≤ c)
    (every : r ≤ i + j + k) (twice : x + y + z = 0 → 2 * r ≤ i + j + k) :
    step x y z + r ≤ step a b c := by
  unfold step
  by_cases h : x + y + z = 0
  · have := twice h
    omega
  · omega

theorem upper (x y z a b c i j k : Nat)
    (ha : a ≤ x + i) (hb : b ≤ y + j) (hc : c ≤ z + k) :
    step a b c ≤ step x y z + (i + j + k) := by unfold step; omega

/-- A full band of separation forces a strict transcript increase. -/
theorem crossing (lo hi p : Nat) (hp : 0 < p) (sep : lo + p ≤ hi) :
    lo / p < hi / p := by
  change lo / p + 1 ≤ hi / p
  rw [Nat.le_div_iff_mul_le hp, Nat.add_mul, Nat.one_mul]
  exact Nat.le_trans (Nat.add_le_add_right (Nat.div_mul_le_self lo p) p) sep

theorem margin (h u f b : Nat) (many : h + 2 * u + 10 < f) :
    b + 7 + u + (h + u) ≤ b + (f - 1) := by omega

/-- Decompose the original charge into tree, exceptional and graph inputs. -/
theorem account (r f e g m c w a : Nat) (split : r = f + e + g)
    (tree : f ≤ a) (graph : g * m ≤ c + w) :
    r * m ≤ (a + e) * m + c + w := by
  rw [split, Nat.add_mul, Nat.add_mul, Nat.add_mul]
  have := Nat.mul_le_mul_right m tree
  omega

/-- If a single bit is needed through a positive cofactor pair, it changes
    upwards on any pivotal edge not covered by either correction. -/
theorem pivotal (a₀ a₁ b₀ b₁ j₀ j₁ : Bool)
    (na : a₁ = false) (yb : b₀ = true)
    (no : (a₀ || (b₀ && j₀)) = false) (yes : (a₁ || (b₁ && j₁)) = true) :
    j₀ = false ∧ j₁ = true := by
  cases j₀ <;> cases j₁ <;> simp_all

#print axioms capacity
#print axioms passes
#print axioms charge
#print axioms upper
#print axioms crossing
#print axioms margin
#print axioms account
#print axioms pivotal

end Charge
