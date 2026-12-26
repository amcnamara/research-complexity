import Std

/- Arithmetic only. The order and strict inequalities on good old indices
   are hypotheses. No graph realization or matching bound is formalized. -/
namespace ProbeGaps

theorem spacing (a : Nat → Nat) (step : ∀ i, a i < a (i+1)) (i d : Nat) :
    a i + d ≤ a (i+d) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have next := step (i+d)
    rw [Nat.add_assoc] at next
    omega

theorem accumulate (g : Nat → Nat) (f n : Nat)
    (jump : ∀ i, i+f < n → g i < g (i+f)) (d : Nat) (fit : d*f < n) :
    g 0 + d ≤ g (d*f) := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [Nat.succ_mul] at fit ⊢
    have prev := ih (by omega)
    have more := jump (d*f) fit
    omega

/-- The map a enumerates good indices and is extended by any increasing tail. -/
theorem pack (a g : Nat → Nat) (f n : Nat) (hn : 0 < n)
    (step : ∀ i, a i < a (i+1))
    (ordered : ∀ i j, i ≤ j → j < n → g i ≤ g j)
    (separated : ∀ i j, a i + f ≤ a j → j < n → g i < g j) :
    n ≤ (g (n-1) - g 0 + 1)*f := by
  have jump : ∀ i, i+f < n → g i < g (i+f) :=
    fun i h => separated i (i+f) (spacing a step i f) h
  apply Classical.byContradiction
  intro bad
  have gained := accumulate g f n jump (g (n-1) - g 0 + 1) (by omega)
  have top := ordered ((g (n-1) - g 0 + 1)*f) (n-1) (by omega) (by omega)
  omega

theorem count (H b h f cap : Nat) (wings : b < h → H-b ≤ (cap+1)*f)
    (small : (cap+1)*f + h ≤ H) : h ≤ b := by
  apply Classical.byContradiction
  intro bad
  have := wings (by omega)
  omega

#print axioms spacing
#print axioms accumulate
#print axioms pack
#print axioms count
end ProbeGaps
