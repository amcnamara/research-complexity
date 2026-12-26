import Std

/- A step is allowed to finish the current reserve. Filling keeps
   all old ones and does not reintroduce a retired seed point. -/
namespace ReserveSteps

variable {Word : Type} (s live : Word → Nat) (stage : Nat → Word → Prop)
  (win : Word → Prop) [DecidablePred win] (cut : Nat → Word → Prop)

theorem accumulate (T : Nat) (start : Word) (hstart : stage 0 start)
    (readout : ∀ i x, cut i x → i ≤ s x)
    (step : ∀ i x, i < T → stage i x →
       ∃ y z, cut (s x) y ∧ stage (i+1) z ∧
         (win y → s y ≤ s z ∧ live z < live x) ∧
         (¬win y → s y < s z ∧ live z ≤ live x)) :
    ∃ z, stage T z ∧ s start + T + live z ≤ s z + live start := by
  suffices ∀ i, i ≤ T →
      ∃ x, stage i x ∧ s start + i + live x ≤ s x + live start from
    this T (Nat.le_refl _)
  intro i
  induction i with
  | zero => exact fun _ => ⟨start, hstart, by omega⟩
  | succ i ih =>
    intro hi
    obtain ⟨x, hx, old⟩ := ih (by omega)
    obtain ⟨y, z, hy, hz, keep, restore⟩ := step i x hi hx
    have hxy := readout _ _ hy
    refine ⟨z, hz, ?_⟩
    by_cases h : win y
    · obtain ⟨_, _⟩ := keep h
      omega
    · obtain ⟨_, _⟩ := restore h
      omega

#print axioms accumulate
end ReserveSteps
