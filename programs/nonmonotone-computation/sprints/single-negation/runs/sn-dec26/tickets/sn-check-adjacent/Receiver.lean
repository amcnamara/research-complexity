/- Append to the pinned Lift.lean as in review.md.
   Price ceilings use at-most budgets in both directions. -/
namespace OneDeletion

def Fits {X : Type} (B : Bank X) (budget cap : Nat) (f : Wire X) :=
  ∃ t j, t ≤ cap ∧ j ≤ budget ∧ Has B t j f

variable {n k d s b : Nat} {f : Wire (Fin n → Bool)}

-- The witness is chosen before either bound on the redesigned receiver.
theorem independentReceiver (src : Has (raw n) s (k+d) f) (inc : Up (below n) f) :
    ∃ H : Wire (Space k (Fin n → Bool)), Up (Order k (below n)) H ∧
      Fits (Inputs k (raw n)) d (s+3*k) H ∧
      ∀ j t, Fits (Inputs k (raw n)) j t H →
        Fits (raw n) (k+j) (s-d+t) f := by
  obtain ⟨H, up, built, p, hp, applyH⟩ :=
    reduction (k := k) (q := d) (raw_positive n) src inc
  refine ⟨H, up, ⟨_, _, Nat.le_refl _, Nat.le_refl _, built⟩, ?_⟩
  rintro j t ⟨t', j', ht, hj, actual⟩
  exact ⟨p+t', k+j', by omega, by omega, applyH t' j' actual⟩

-- The premise is needed only if the actual source uses its full budget.
-- It holds for b = W(4s) by reading the enlarged domain as a Boolean cube.
theorem adjacentCeiling (src : Fits (raw n) (k+1) s f) (inc : Up (below n) f)
    (bound : k+1 ≤ s → ∀ H : Wire (Space k (Fin n → Bool)),
      Up (Order k (below n)) H → Fits (Inputs k (raw n)) 1 (4*s) H →
        Fits (Inputs k (raw n)) 0 b H) :
    Fits (raw n) k (s+b) f := by
  obtain ⟨t, j, ht, hj, actual⟩ := src
  by_cases slack : j ≤ k
  · exact ⟨t, j, by omega, slack, actual⟩
  have eq : j = k+1 := by omega
  subst j
  have price : k+1 ≤ t := by
    obtain ⟨_, run, _⟩ := actual
    exact run.le
  obtain ⟨H, up, ⟨c, l, hc, hl, lifted⟩, useH⟩ :=
    independentReceiver (k := k) (d := 1) actual inc
  have cheap := bound (by omega) H up ⟨c, l, by omega, hl, lifted⟩
  obtain ⟨cost, paid, hc', hp, recovered⟩ := useH 0 b cheap
  exact ⟨cost, paid, by omega, by omega, recovered⟩

#print axioms independentReceiver
#print axioms adjacentCeiling

end OneDeletion
