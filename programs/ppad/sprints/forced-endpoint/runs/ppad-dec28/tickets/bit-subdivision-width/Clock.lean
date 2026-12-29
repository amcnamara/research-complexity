import Std

namespace DenseSubdivision
abbrev Triple := Bool × Bool × Bool

def guard (e : Bool) (r : Triple) : Triple :=
  (e, r.1 && !r.2.2, r.2.1)

def empty : Triple := (false, false, false)

theorem guard_ok (e f : Bool) (r s : Triple) :
    guard e r = s ∧ guard f s = r ↔
      e = false ∧ f = false ∧ r = empty ∧ s = empty := by
  rw [and_congr_right (fun h => show guard f s = r ↔ guard f (guard e r) = r from
    by rw [h])]
  obtain ⟨a,b,c⟩ := r
  cases e <;> cases f <;> cases a <;> cases b <;> cases c <;>
    simp [guard, empty, eq_comm]

abbrev Word := Bool × Bool × Bool × Bool
def fw (z : Word) : Word := (z.2.2.2, z.1, z.2.1, z.2.2.1)
def bw (z : Word) : Word := (z.2.1, z.2.2.1, z.2.2.2, z.1)
def low (z : Word) := z.1 || z.2.1
def high (z : Word) := z.2.2.1 || z.2.2.2
def tag (z : Word) := low z || high z
def red (z : Word) := z.2.1 || z.2.2.1

-- The clock does not require a one-hot hypothesis to certify the tag,
-- colour, and inverse pulse on an incident pair.
theorem phase_rules (z : Word) (p enabled : Bool) :
    bw (fw z) = z ∧ fw (bw z) = z ∧
    tag (fw z) = tag z ∧ tag (bw z) = tag z ∧
    red (fw z) = low z ∧ red (bw z) = high z ∧
    ((p ^^ (enabled && z.2.2.2)) ^^ (enabled && (fw z).1)) = p ∧
    ((p ^^ (enabled && z.1)) ^^ (enabled && (bw z).2.2.2)) = p := by
  obtain ⟨a,b,c,d⟩ := z
  cases a <;> cases b <;> cases c <;> cases d <;> cases p <;> cases enabled <;> decide

#print axioms guard_ok
#print axioms phase_rules
end DenseSubdivision
