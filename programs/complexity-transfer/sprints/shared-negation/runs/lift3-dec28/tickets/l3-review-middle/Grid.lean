import Mathlib.Data.Nat.Basic

namespace MiddleCheck

theorem identityPadding (n g x : ℕ) (pos : 0 < g) (range : g ≤ n) (size : x ≤ n) :
    let pad := n - g * (x/g)
    pad ≤ n ∧ n ≤ x + pad ∧ x + pad < n+g ∧
    n-g+1 ≤ 2*n - (x+pad) ∧ 2*n - (x+pad) ≤ n := by
  have count := Nat.mul_div_le x g
  have rem := Nat.mod_lt x pos
  have eq := Nat.mod_add_div x g
  dsimp
  omega

def Guess (n g q : ℕ) : Prop := q ≤ n ∧ g ∣ q

def Pass (n g R q : ℕ) (hit : ℕ → Prop) :=
  ∀ p, Guess n g p → q ≤ p → R+p+2*g ≤ 2*n → ¬hit (R+p+2*g)

/-- Complementary tests only need to distinguish two ranges of nullity.
The witness to a failed guard is an actual tested index. -/
theorem reject (n g R e q : ℕ) (pos : 0 < g) (supp : e ≤ 2*n)
    (rank : e ≤ R+n) (grid : Guess n g q) (high : R+q+3*g ≤ e)
    (hit : ℕ → Prop)
    (on : ∀ j ≤ 2*n, j+g ≤ e → e < j+2*g → hit j) :
    ¬Pass n g R q hit := by
  let a := e - (R+q+3*g)
  let p := q + a/g*g
  have low := Nat.mod_lt a pos
  have eq := Nat.mod_add_div' a g
  have h : R+p+3*g ≤ e ∧ e < R+p+4*g := by
    unfold p
    unfold a at *
    omega
  have legal : Guess n g p := by
    obtain ⟨_, k, hk⟩ := grid
    refine ⟨by omega, k+a/g, ?_⟩
    change q + a/g*g = g*(k+a/g)
    rw [Nat.mul_add, ← hk, Nat.mul_comm g (a/g)]
  intro pass
  exact pass p legal (Nat.le_add_right _ _) (by omega) (on _ (by omega) (by omega) (by omega))

/-- The high and low guarantees may both be absent in the intermediate
range. The target guarantees only apply for the specified residual sizes. -/
theorem decide (n g R r y d e : ℕ) (pos : 0 < g) (maxR : R ≤ n)
    (lo : n ≤ y) (hi : y < n+g) (primal : r+d=y) (dual : r+e=R+n)
    (hit test : ℕ → Prop) (yes : Prop)
    (off : ∀ j ≤ 2*n, e+g ≤ j → ¬hit j)
    (on : ∀ j ≤ 2*n, j+g ≤ e → e < j+2*g → hit j)
    (sound : ∀ q, Guess n g q → d < (q-g)+5*g → test q → yes)
    (complete : ∀ q, Guess n g q → (q-g = 0 ∨ (q-g)+g ≤ d) →
      d < (q-g)+3*g → yes → test q) :
    (∃ q, Guess n g q ∧ Pass n g R q hit ∧ test q) ↔ yes := by
  constructor
  · rintro ⟨q, grid, pass, voted⟩
    have bound : ¬R+q+3*g ≤ e := fun le =>
      reject n g R e q pos (by omega) (by omega) grid le hit on pass
    exact sound q grid (by omega) voted
  · intro hy
    let q := g * ((n-r)/g)
    have small : q ≤ n-r := Nat.mul_div_le _ _
    have large : n-r < q+g := by
      have eq := Nat.mod_add_div (n-r) g
      have rem := Nat.mod_lt (n-r) pos
      unfold q
      omega
    have grid : Guess n g q := ⟨by omega, (n-r)/g, rfl⟩
    refine ⟨q, grid, ?_, complete q grid (by omega) (by omega) hy⟩
    intro p _ ge limit
    exact off _ limit (by omega)

#print axioms identityPadding
#print axioms reject
#print axioms decide
end MiddleCheck
