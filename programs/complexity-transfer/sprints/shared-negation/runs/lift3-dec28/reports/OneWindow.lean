import Mathlib.Tactic

/-! Numerical part of reducing the independent-mask tests to one pair of
    complementary weight intervals.  No rank hypothesis is inferred here. -/
namespace LiftThree.OneWindow

def base (x g : ℕ) := x / g * g
def pad (n x g : ℕ) := n - base x g

theorem floor_bounds (x g : ℕ) (hg : 0 < g) :
    base x g ≤ x ∧ x < base x g + g := by
  have eq := Nat.mod_add_div x g
  have lt := Nat.mod_lt x hg
  unfold base
  rw [Nat.mul_comm]
  omega

theorem central {n x g : ℕ} (hx : x ≤ n) (hg : 0 < g) :
    let y := x + pad n x g
    n ≤ y ∧ y < n + g ∧ 2 * n - y ≤ n ∧ n < (2 * n - y) + g := by
  have := floor_bounds x g hg
  dsimp [pad]
  omega

theorem ranks {n x r R g : ℕ} (hx : x ≤ n) (hr : r ≤ x)
    (hR : r ≤ R) (hg : 0 < g) :
    let p := pad n x g
    x + p - (r + p) = x - r ∧
    R + n - (r + p) = R - r + base x g := by
  have := floor_bounds x g hg
  dsimp [pad]
  omega

/-- Natural-number versions without truncated threshold subtractions. -/
def pass (a r q g : ℕ) : Prop := a ≤ r + q + g

theorem sufficient_guess {a y r g : ℕ} (lo : a ≤ y) (hi : y < a + g)
    (rk : r ≤ y) (hg : 0 < g) :
    let q := base (a - r) g
    q ≤ a ∧ pass a r q g ∧ q ≤ y - r ∧ y - r < q + 2*g := by
  have := floor_bounds (a - r) g hg
  dsimp [pass]
  omega

theorem passing_guess {a y r q g : ℕ} (hi : y < a + g)
    (guard : a < r + q + 2*g) (hg : 0 < g) : y - r < q + 3*g := by
  omega

theorem guard_dual {n R r q g : ℕ} (hr : r ≤ R + n) :
    (R + n - r ≥ R + q + 2*g ↔ r + q + 2*g ≤ n) ∧
    (R + n - r + g ≤ R + q + 2*g ↔ pass n r q g) := by
  unfold pass
  omega

/-- If dummy columns are independent new units, their target part is zero. -/
theorem fixed_zero {X D Y : Type*} (f : X → Y) (allowed : X → Prop)
    (slots : D → Prop) (target : Y) (z : D) (hz : slots z) :
    (∃ x d, allowed x ∧ slots d ∧ (f x, d) = (target, z)) ↔
    (∃ x, allowed x ∧ f x = target) := by
  constructor
  · rintro ⟨x, d, hx, _, eq⟩
    exact ⟨x, hx, congrArg Prod.fst eq⟩
  · rintro ⟨x, hx, he⟩
    exact ⟨x, z, hx, hz, by rw [he]⟩

#print axioms floor_bounds
#print axioms central
#print axioms ranks
#print axioms sufficient_guess
#print axioms passing_guess
#print axioms guard_dual
#print axioms fixed_zero

end LiftThree.OneWindow
