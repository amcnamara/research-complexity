import Std

/- A slot is counted once even if many fields read its record. -/
namespace Suffix.Balance

/-- Split the slots of a multiply read child between two readers. -/
theorem splitReaders (w n : Nat) (cap : n ≤ 2*w) :
    min n w + (n - min n w) = n ∧ min n w ≤ w ∧ n - min n w ≤ w := by
  omega

/-- Of the t assigned slots, h come from children with a weak name.
    v counts the active assigned and active local slots. The only
    outside slots l charged here are local ones when d = 0. -/
theorem row (w d t h v l e : Nat)
    (arity : d ≤ 2)
    (child : t+h ≤ 2*w*d)
    (parent : v+l+w*d ≤ t+2*w)
    (outside : d = 0 ∨ l = 0)
    (cases : d = 0 ∨ (h = 0 ∧ v ≤ 2*w+e) ∨ t+w ≤ 2*w*d) :
    2*t + v + h + l ≤ 2*w + 4*w*d + e := by
  have tri : d = 0 ∨ d = 1 ∨ d = 2 := by omega
  rcases tri with hd | hd | hd <;> subst d <;> simp at * <;> omega

/-- One good position with r copies in the observed map and a
    outside the paid list. Keep one unit of surplus when a = 0.
    The aggregate loss is bounded by the number of occurrences
    off the maxima and the masses of inactive gates. -/
theorem position (r a : Nat) (active : Bool) (cap : r ≤ 3) (sub : a ≤ r) :
    2*r + (if active ∧ a = 0 then 1 else 0) ≤
      2*(r-a) + (if active then (r-a)+(3-r) else 0) +
      (if active then 3*(a-1) else 2*a) := by
  cases active <;> by_cases zero : a = 0 <;> simp [zero] <;> omega

/-- The sign of the majority of three occurrences is sufficient. -/
theorem minority (j r : Nat) (copies : j+r = 3) (few : j ≤ 1) :
    2*j ≤ r := by omega

/-- Sum of row counts in one experiment. z is fully paid positions
    of active gates, p and q are paid and unpaid mixed slots.
    Missing slots have already been included in the error terms. -/
theorem direction (n c z p q t v l M U e₁ e₂ e₃ : Nat)
    (mix : c = p+q)
    (pay : q ≤ z + e₁)
    (items : 2*n + z ≤ 2*t + v + e₂)
    (rows : 2*t + v + p + l ≤ 2*M + 4*U + e₃) :
    2*n + c + l ≤ 2*M + 4*U + e₁ + e₂ + e₃ := by omega

/-- M = m*w, K = s*k. The second experiment only reaches the
    earlier gates. Its excluded part has at most l slots on full
    rows and cLate on rows with exactly one weak name, up to error. -/
theorem cancel (M K nR nJ uR uJ cEarly cLate cJ jEarly l e₀ e₁ e₂ e₃ : Nat)
    (source : 6*K ≤ nR + nJ + e₀)
    (slotsR : nR + uR = 2*M)
    (slotsJ : nJ + uJ = 2*M)
    (first : 2*nR + cEarly + cLate ≤ 2*M + 4*uJ + e₁)
    (second : 2*jEarly + cJ + l ≤ 2*M + 4*uR + e₂)
    (tail : 2*nJ ≤ 2*jEarly + l + cLate + e₃) :
    36*K + cEarly + cJ ≤ 20*M + 6*e₀ + e₁ + e₂ + e₃ := by omega

#print axioms splitReaders
#print axioms row
#print axioms position
#print axioms minority
#print axioms direction
#print axioms cancel
end Suffix.Balance
