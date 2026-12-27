import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.LinearCombination

/- Exact integer factors for the difference of a square and its parity bit.
   Shift the lower endpoint of the score interval to zero before use. -/
namespace FoldList

abbrev Term := (ℕ → ℕ) × (ℕ → ℕ)

def hi (c u : ℕ) := u - c
def lo (c u : ℕ) := c - u
def reflect (c u : ℕ) := hi c u + lo c u

def bitLoss (u v : ℕ) : ℤ := if u % 2 = v % 2 then 0 else 1
def dist (u v : ℕ) : ℤ := ((u : ℤ) - (v : ℤ))^2

def value (u v : ℕ) : List Term → ℤ
  | [] => 0
  | p :: ps => (p.1 u : ℤ) * p.2 v + value u v ps

def pull (c : ℕ) (p : Term) : Term :=
  (p.1 ∘ reflect c, p.2 ∘ reflect c)

def factors : ℕ → ℕ → List Term
  | 0, _ => []
  | n+1, k =>
    let c := k / 2
    (fun u => 4 * hi c u, lo c) :: (fun u => 4 * lo c u, hi c) ::
      (factors n (k-c)).map (pull c)

theorem step (u v c : ℕ) :
    dist u v = ((4 * hi c u : ℕ) : ℤ) * lo c v +
      (((4 * lo c u : ℕ) : ℤ) * hi c v + dist (reflect c u) (reflect c v)) := by
  have hu : (u : ℤ) = (c : ℤ) + hi c u - lo c u := by unfold hi lo; omega
  have hv : (v : ℤ) = (c : ℤ) + hi c v - lo c v := by unfold hi lo; omega
  have zu : (hi c u : ℤ) * lo c u = 0 := by
    rcases le_total c u with h | h <;> simp [hi, lo, Nat.sub_eq_zero_of_le h]
  have zv : (hi c v : ℤ) * lo c v = 0 := by
    rcases le_total c v with h | h <;> simp [hi, lo, Nat.sub_eq_zero_of_le h]
  unfold dist reflect
  rw [hu, hv]
  push_cast
  linear_combination -4 * zu - 4 * zv

theorem bit (u v c : ℕ) :
    bitLoss u v = bitLoss (reflect c u) (reflect c v) := by
  unfold bitLoss reflect hi lo
  split <;> split <;> omega

theorem bound {u k : ℕ} (h : u ≤ k) : reflect (k/2) u ≤ k - k/2 := by
  unfold reflect hi lo
  omega

theorem liftValue (ps : List Term) (c u v : ℕ) :
    value u v (ps.map (pull c)) = value (reflect c u) (reflect c v) ps := by
  induction ps with
  | nil => rfl
  | cons p ps ih => simp only [List.map_cons, value, pull, Function.comp_apply] at *; rw [ih]

theorem exactLoss (n k u v : ℕ) (hk : k ≤ 2^n) (hu : u ≤ k) (hv : v ≤ k) :
    dist u v = value u v (factors n k) + bitLoss u v := by
  induction n generalizing k u v with
  | zero =>
    simp only [pow_zero] at hk
    have h : u = 0 ∨ u = 1 := by omega
    have g : v = 0 ∨ v = 1 := by omega
    rw [factors, value]
    rcases h with rfl|rfl <;> rcases g with rfl|rfl <;> decide
  | succ n ih =>
    rw [pow_succ] at hk
    have next : k - k/2 ≤ 2^n := by omega
    rw [step u v (k/2), ih _ _ _ next (bound hu) (bound hv), bit u v (k/2)]
    simp only [factors, value, liftValue, add_assoc]

theorem length (n k : ℕ) : (factors n k).length = 2*n := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih =>
    simp only [factors, List.length_cons, List.length_map, ih]
    omega

theorem magnitude (n k : ℕ) (p : Term) (mem : p ∈ factors n k) (u : ℕ) (hu : u ≤ k) :
    p.1 u ≤ 4*k ∧ p.2 u ≤ k := by
  induction n generalizing k p u with
  | zero => simp [factors] at mem
  | succ n ih =>
    simp only [factors, List.mem_cons, List.mem_map] at mem
    rcases mem with rfl | rfl | ⟨q,hq,rfl⟩
    · simp only [hi, lo]; omega
    · simp only [hi, lo]; omega
    · have := ih _ q hq _ (bound hu)
      simp only [pull, Function.comp_apply]
      omega

#print axioms exactLoss
#print axioms length
#print axioms magnitude
end FoldList
