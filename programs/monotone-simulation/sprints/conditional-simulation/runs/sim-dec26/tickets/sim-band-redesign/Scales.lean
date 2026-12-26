import Std

namespace OrderRedesign

/- Either information inequality contradicts the proposed slack.
   These are scaled nonnegative terms after division by the block count.
   The supplied quantities already include the logarithm factor. -/
theorem gap (info unit residual err slack base : Nat)
    (bound : base ≤ info+unit+residual+err)
    (cheap : info+err+slack ≤ base)
    (large : unit+residual < slack) : False := by omega

/- The auxiliary positive term drops by R at the endpoints.
   The offset is -R and the predictor is zero. -/
theorem correctEnds (start finish R : Nat) (cap : finish ≤ R) :
    R ≤ start+R ∧ finish+0 ≤ R := by omega

/- Every address comparison uses just a weight guard. Its odd
   comparison uses the current answer only inside the chosen interval. -/
theorem oddCut (slot j f answer : Nat)
    (bit : f ≤ 1) (correct : slot = j → answer = f) :
    (2*slot+f ≥ 2*j+1) ↔ (slot > j ∨ (slot ≥ j ∧ answer = 1)) := by
  by_cases eq : slot = j
  · have e := correct eq
    omega
  · omega

theorem evenCut (slot j f : Nat) (bit : f ≤ 1) :
    (2*slot+f ≥ 2*j) ↔ (slot ≥ j) := by omega

/- The leading f = 0 and trailing f = 1 may be absent. No fall
   can appear within a layer with a single address. -/
theorem noFall (x y addr : Nat) (ordered : 2*addr+x ≤ 2*addr+y) :
    x ≤ y := by omega

theorem localSlack (h j g m k r : Nat) (jm : j = 4*k)
    (money : r ≤ k*h) (fits : 2*(g*m) ≤ h) :
    r+j*g*m+k*h ≤ j*h := by
  rw [jm]
  have b := Nat.mul_le_mul_left k fits
  have w : 2*(k*(g*m)) ≤ k*h := by
    rw [Nat.mul_left_comm]
    exact b
  rw [Nat.mul_assoc 4 k g, Nat.mul_assoc 4 (k*g) m, Nat.mul_assoc k g m,
      Nat.mul_assoc 4 k h]
  omega

#print axioms gap
#print axioms correctEnds
#print axioms oddCut
#print axioms evenCut
#print axioms noFall
#print axioms localSlack
end OrderRedesign
