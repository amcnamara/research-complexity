import Std

namespace BandRouting

/-- Record only strict rises on an ordered bridge. -/
def change {ι : Type} (x y : ι → Bool) := fun j => y j && !(x j)

theorem recover {ι : Type} (x y : ι → Bool)
    (h : ∀ j, x j = true → y j = true) :
    x = fun j => y j && !(change x y j) := by
  funext j
  have hj := h j
  simp only [change]
  revert hj
  generalize x j = b
  generalize y j = a
  decide +revert

/-- Equal schedule entries and yes indices make the yes image a function
    of the no image. Equal bridge masks then force equality going backwards.
    Indices 0,...,k denote k+1 stages here. -/
theorem paths {ι : Type} (a b c d : Nat → ι → Bool) (k : Nat)
    (left : ∀ i, i < k → ∀ j, b i j = true → a (i+1) j = true)
    (right : ∀ i, i < k → ∀ j, d i j = true → c (i+1) j = true)
    (masks : ∀ i, i < k → change (b i) (a (i+1)) = change (d i) (c (i+1)))
    (same : ∀ i, i ≤ k → b i = d i → a i = c i)
    (last : b k = d k) : ∀ i, i ≤ k → b i = d i := by
  induction k with
  | zero =>
    intro i hi
    have h : i = 0 := by omega
    subst i
    exact last
  | succ k ih =>
    have aeq := same (k+1) (by omega) last
    have step : b k = d k := by
      have h := recover (b k) (a (k+1)) (left k (by omega))
      rw [masks k (by omega), aeq] at h
      exact h.trans (recover (d k) (c (k+1)) (right k (by omega))).symm
    intro i hi
    by_cases small : i ≤ k
    · exact ih (fun j hj => left j (by omega)) (fun j hj => right j (by omega))
        (fun j hj => masks j (by omega)) (fun j hj => same j (by omega)) step i small
    · have e : i = k+1 := by omega
      subst i
      exact last

/-- On a fixed tree of maps, the first different losing choice would give
    different images. No inversion procedure is required. -/
theorem choices {X W : Type} (z w : Nat → X) (b d : Nat → W) (k : Nat)
    (fixed : ∀ i, i < k → (∀ j, j < i → z j = w j) → b i = d i → z i = w i)
    (images : ∀ i, i < k → b i = d i) : ∀ i, i < k → z i = w i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    exact fixed i hi (fun j hj => ih j hj (by omega)) (images i hi)

#print axioms recover
#print axioms paths
#print axioms choices

end BandRouting
