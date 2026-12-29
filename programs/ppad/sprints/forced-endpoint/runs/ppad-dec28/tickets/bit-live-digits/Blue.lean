import Std

namespace BlueControls

-- left = true switches the successor offset. v means that the arm
-- allows the current witness. The helpers are evaluated at a mutual pair.
def ok (t left v x y : Bool) : Prop :=
  let a := t && left && v
  let b := t && (left || !v)
  y = !(x || a) ∧ x = (y && b)

theorem solve (t left v x y : Bool) :
    ok t left v x y ↔
    (t = false ∨ v = true) ∧ x = false ∧ y = !(t && left) := by
  unfold ok
  cases t <;> cases left <;> cases v <;> cases x <;> cases y <;> decide

-- Return at i and arrival at j with no extra port.
def back (t left : Bool) := t && !left
def next (t : Bool) := !(t || t)

theorem same (left v x y : Bool) (h : ok true left v x y) :
    back true left = y ∧ next true = x ∧ v = true := by
  rw [solve] at h
  simp at h
  simp [back,next,h]

theorem reset (left v x y : Bool) (h : ok false left v x y) :
    x = false ∧ y = true ∧ back false left = false := by
  rw [solve] at h
  simp at h
  simp [h,back]

-- On the tag-one slice the only colour and path-bit solutions
-- form a two-edge path, since their data agree by 'same'.
theorem path (q b u d : Bool) :
    (u = !q ∧ d = q ∧ q = d ∧ b = false) ↔
    ((q,b,u,d) = (false,false,true,false) ∨
     (q,b,u,d) = (true,false,false,true)) := by
  cases q <;> cases b <;> cases u <;> cases d <;> decide

-- All low digits of an offset are either lost, visible, or available
-- outside R. Charge the first two categories across both old maps.
theorem offsets {m w V q z : Nat} (hw : 0 < w)
    (core : 1000*V ≤ 1082*m)
    (kept : 39795*(m*w) ≤ 10000*q)
    (charge : 996*(z*w) + 1000*q ≤ 1000*(V*w)+4000*(m*w)) :
    1000*z ≤ 1107*m := by
  apply Nat.le_of_mul_le_mul_right _ hw
  have hv := Nat.mul_le_mul_right w core
  simp only [Nat.mul_assoc] at hv ⊢
  omega

theorem switches {w hidden frozen : Nat} (large : 3000 ≤ w)
    (enough : 3*w ≤ 1000*hidden)
    (other : 100000*frozen ≤ 202*w) :
    frozen+2 ≤ hidden := by omega

-- Quantities use a common integer scaling, with M for mD.
-- Every remaining loss needs BOTH offset incidences. The second
-- incidence may instead be paid for by the unavailable return P_i.
theorem remaining {M pairs bad V ports z removed : Nat}
    (many : 1995*M ≤ 1000*pairs)
    (cost : 1000*bad ≤ 103*M)
    (core : 1000*V ≤ 1082*M)
    (p : ports ≤ V) (h : 1000*z ≤ 1107*M)
    (drop : 2000*removed ≤ 1001*(4*bad+2*ports+z+2*bad)) :
    48*M + 1000*removed ≤ 1000*pairs := by omega

#print axioms solve
#print axioms same
#print axioms reset
#print axioms path
#print axioms offsets
#print axioms switches
#print axioms remaining
end BlueControls
