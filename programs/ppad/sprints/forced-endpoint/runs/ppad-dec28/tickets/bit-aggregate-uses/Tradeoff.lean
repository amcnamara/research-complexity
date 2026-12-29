import Std

namespace Aggregate
/- All inequalities here can be multiplied by the number of
   equally weighted outcomes before using natural arithmetic. -/

/-- t extra slots away from the maximum, z positions with no
    unpaid copy, omitted positions divided into ordinary losses
    and positions excluded owing to multiplicity. -/
theorem active (k w b t h z loss bad : Nat)
    (width : k ≤ w) (population : 2*k ≤ loss+bad+z+b+t)
    (mass : h ≤ b+t) (location : h ≤ t ∨ b ≤ w) :
    h ≤ z+loss+bad+2*(w-k)+2*t := by omega

/-- Y counts two names per inactive gate, so a missing
    inactive position costs at most three occurrences. -/
theorem inactive (Y Ih Io W q delta r e s loss exc bad : Nat)
    (inventory : 3*Y ≤ Ih+Io+loss+3*bad)
    (bypass : Ih ≤ Y+q+exc)
    (rows : W+q = Ih+delta+r+e)
    (charge : s = 2*r+q) :
    2*W ≤ Io+s+2*delta+2*e+loss+3*exc+3*bad := by omega

/-- D is the number of missing argument positions (including the
    input-wire allowance). A and I count its active and inactive
    parts in the first experiment. X and Z are nontriple slots
    in nonweak names of J and R. -/
theorem layout (M K D A I nR nJ uR uJ X Z c S T e₁ e₂ e₃ : Nat)
    (partition : A+I ≤ D)
    (good : nR+nJ+3*D = 6*K)
    (left : nR+uR = 2*M) (right : nJ+uJ = 2*M)
    (first : 2*nR+c+S+4*X ≤ 2*M+4*uJ+A+e₁)
    (second : 2*nJ+T+4*Z ≤ 2*M+4*uR+c+e₂)
    (coupled : 2*uJ ≤ 4*S+3*T+c+4*X+3*I+e₃) :
    120*K+12*(X+Z) ≤ 66*M+64*D+4*e₁+3*e₂+e₃ := by
  have slack : S+T+4*(X+Z)+36*K ≤ 20*M+18*D+A+e₁+e₂ := by omega
  have price : 12*K ≤ 6*M+6*D+3*(S+T)+A+3*I+e₁+e₃ := by omega
  omega

/-- One position is paid either by countable moderate
    occurrences or by excess uses alone. -/
theorem localCost (uses : Nat) (many : uses ≥ 4) :
    64 ≤ 12*(if uses ≤ 6 then uses else 0)+16*(uses-3) := by
  split <;> omega

/-- N ≥ 4M, L ≤ 2K+round. P genuine triples, F positions with
    four to six uses, H with at least seven, B omissions. -/
theorem price (M K N L U P D F H B X err weak round : Nat)
    (parts : P+D = 2*K) (exceptional : D = F+H+B)
    (spent : 3*P+4*F+7*H ≤ U)
    (moderate : 4*F ≤ X+weak)
    (bound : 120*K+12*X ≤ 66*M+64*D+err)
    (target : 4*M ≤ N) (source : L ≤ 2*K+round) :
    216*L ≤ 33*N+32*U+224*B+24*weak+2*err+216*round := by
  omega

theorem budget (N L U err : Nat)
    (price : 216*L ≤ 33*N+32*U+err) (total : U ≤ 3*L) :
    120*L ≤ 33*N+err := by omega

theorem uncapped (N L U err : Nat)
    (price : 216*L ≤ 33*N+32*U+err) (slots : U ≤ N) :
    216*L ≤ 65*N+err := by omega

#print axioms active
#print axioms inactive
#print axioms layout
#print axioms localCost
#print axioms price
#print axioms budget
#print axioms uncapped
end Aggregate
