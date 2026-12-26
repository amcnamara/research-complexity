import Std

namespace BandFaces

/-- The common clique has b-K vertices. The private cliques can
    contribute K-l or K-(h+1), but the two sides cannot mix. -/
theorem eitherModule (b K l h native matchSize : Nat)
    (lk : l ≤ K) (hk : h+1 ≤ K) (kb : K ≤ b)
    (cap : matchSize ≤ h+1) :
    b ≤ b-K + max (K-l+native) (K-(h+1)+matchSize) ↔
      l ≤ native ∨ matchSize = h+1 := by omega

/-- An outsider only has b-2 available incident edges. -/
theorem outside (b deg count : Nat) (big : 2 ≤ b)
    (avail : deg ≤ b-2) (clique : count ≤ deg+1) :
    count < b := by omega

/-- u data vertices, A selectors, T panel vertices in total. -/
theorem countCore (b K l h u A T : Nat) (lk : l ≤ K)
    (hk : h+1 ≤ K) (kb : K ≤ b) (defK : K = max l (h+1)) :
    b-K + (K-l) + u + (K-(h+1)) + A + T ≤ b+u+A+T := by omega

/-- One choice of auxiliary edges works for the native interval and
    for all upward changes at its no words. -/
theorem internalPad (P w a q e C J N H : Nat)
    (small : C+N ≤ P) (large : P ≤ C+J)
    (inside : a ≤ q) (top : q ≤ N) (stop : e ≤ q)
    (width : q-a+1 ≤ w) (reserve : H ≤ w-(q-a+1)+(q-e)) :
    ∃ x : Nat, x ≤ J ∧ C+x+a = P ∧
      C+x+q < P+w ∧ C+x+e+H < P+w := by
  refine ⟨P-C-a, ?_⟩
  omega

/-- Each smaller block has capacity r. Boundary drops cost at most
    one apiece. Added terminal constant tails cost no drops. -/
theorem tiled (m : Nat → Nat) (r J : Nat) (sum : Nat → Nat)
    (base : sum 0 = 0)
    (step : ∀ i, i < J → sum (i+1) ≤ sum i + m i)
    (localBound : ∀ i, i < J → m i ≤ r) : sum J ≤ J*r := by
  induction J with
  | zero => simp [base]
  | succ j ih =>
    have prev := ih (fun i hi => step i (by omega))
      (fun i hi => localBound i (by omega))
    have here := step j (by omega)
    have cap := localBound j (by omega)
    rw [Nat.succ_mul]
    omega

#print axioms eitherModule
#print axioms outside
#print axioms countCore
#print axioms internalPad
#print axioms tiled

end BandFaces
