import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
The branching obstruction in error.md. A rank has a nondecreasing transcript
and the weight of an increasing word within each transcript. The nodes
at the next depth include the child inputs. The other nonempty unions
only have to be comparable to one child and to their parent.

The numerical hypotheses on the layer polynomial are the consequences
of the ordinary interval Markov inequality and nearest-integer rounding.
The application to columns and construction of the tree are hand arguments.
-/
namespace Exposure
open Finset

variable {X Y : Type*} [Preorder X]

theorem rank_order (g : ℕ) (b w : X → ℕ) (h : X → Y)
    (size : ∀ x, w x ≤ g) (ordered : Monotone b)
    (within : ∀ x y, x ≤ y → b x = b y →
      w x ≤ w y ∧ (w x = w y → h x = h y))
    (x y : X) (le : x ≤ y) :
    (g+1) * b x + w x ≤ (g+1) * b y + w y ∧
    ((g+1) * b x + w x = (g+1) * b y + w y → h x = h y) := by
  rcases (ordered le).eq_or_lt with e|lt
  · have a := within x y le e
    rw [e]
    exact ⟨Nat.add_le_add_left a.1 _, fun he => a.2 (Nat.add_left_cancel he)⟩
  · have a := Nat.mul_le_mul_left (g+1) (Nat.succ_le_of_lt lt)
    rw [Nat.mul_succ] at a
    have := size x
    constructor <;> omega

theorem numerical {δ D k B V : ℝ} (pos : 0 < δ) (small : δ ≤ 1) (kp : 0 < k)
    (many : 32 * D^2 ≤ δ*k)
    (rounding : B ≤ 2 + V/2)
    (markov : k*V ≤ 2*D^2*B)
    (jump : 3*δ/4 ≤ V) : False := by
  have vp : 0 < V := by linarith
  have a : k*V ≤ 2*D^2*(2 + V/2) :=
    markov.trans (mul_le_mul_of_nonneg_left rounding (by positivity))
  have b : k*V ≤ (δ*k/16)*(2 + V/2) :=
    a.trans (mul_le_mul_of_nonneg_right (by linarith) (by positivity))
  have c : V ≤ δ/16 * (2 + V/2) := by
    apply le_of_mul_le_mul_left _ kp
    linarith
  nlinarith [mul_le_mul_of_nonneg_right small vp.le]

/-- A fixed-word test on unions forces a strictly smaller child. -/
theorem drop {ι : Type*} (ρ : X → ℕ) (h : X → Y)
    (order : ∀ x y, x ≤ y → ρ x ≤ ρ y ∧ (ρ x = ρ y → h x = h y))
    (v : X) (child : ι → X) (join : Finset ι → X)
    (edge : ∀ i, child i ≤ v)
    (sandwich : ∀ t, t.Nonempty → join t ≤ v ∧ ∃ i, child i ≤ join t)
    (test : (∀ t, t.Nonempty → h (join t) = h v) → False) :
    ∃ i, ρ (child i) < ρ v := by
  by_contra! none
  apply test
  intro t ht
  obtain ⟨up, i, lo⟩ := sandwich t ht
  have low := (order _ _ lo).1
  have high := order _ _ up
  have eq := le_antisymm (order _ _ (edge i)).1 (none i)
  exact high.2 (by omega)

/-- Nodes may be represented by their inputs, even with variable fan-in. -/
theorem descent (ρ : X → ℕ) (h : X → Y) (L : ℕ)
    (order : ∀ x y, x ≤ y → ρ x ≤ ρ y ∧ (ρ x = ρ y → h x = h y))
    (nodes : ℕ → X → Prop) (root : X) (start : nodes 0 root) (cap : ρ root < L)
    (k : ℕ → ℕ)
    (child : ∀ j, X → Fin (k j) → X)
    (join : ∀ j, X → Finset (Fin (k j)) → X)
    (edge : ∀ j, j < L → ∀ v, nodes j v → ∀ i,
      child j v i ≤ v ∧ nodes (j+1) (child j v i))
    (sandwich : ∀ j, j < L → ∀ v, nodes j v → ∀ t, t.Nonempty →
      join j v t ≤ v ∧ ∃ i, child j v i ≤ join j v t)
    (δ : ℝ) (pos : 0 < δ) (small : δ ≤ 1)
    (analytic : ∀ j, j < L → ∀ v, nodes j v →
      (∀ t, t.Nonempty → h (join j v t) = h v) →
      ∃ D B V : ℝ, 0 < (k j : ℝ) ∧ 32 * D^2 ≤ δ*k j ∧
        B ≤ 2 + V/2 ∧ (k j : ℝ)*V ≤ 2*D^2*B ∧ 3*δ/4 ≤ V) : False := by
  have step : ∀ j, j ≤ L → ∃ v, nodes j v ∧ ρ v + j ≤ ρ root := by
    intro j hj
    induction j with
    | zero => exact ⟨root, start, le_rfl⟩
    | succ j ih =>
      obtain ⟨v, hv, hr⟩ := ih (by omega)
      have jl : j < L := hj
      have e := edge j jl v hv
      obtain ⟨i, hi⟩ := drop ρ h order v (child j v) (join j v)
        (fun i => (e i).1) (sandwich j jl v hv) (by
          intro flat
          obtain ⟨_, _, _, kp, many, rounding, markov, jump⟩ := analytic j jl v hv flat
          exact numerical pos small kp many rounding markov jump)
      exact ⟨child j v i, (e i).2, by omega⟩
  obtain ⟨v, _, bad⟩ := step L le_rfl
  omega

#print axioms rank_order
#print axioms numerical
#print axioms drop
#print axioms descent
end Exposure
