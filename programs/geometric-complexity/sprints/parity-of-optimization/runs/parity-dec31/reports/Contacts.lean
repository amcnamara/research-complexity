import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Rat.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Structural lemmas about height classes, simultaneous restrictions and tags. -/
namespace Contacts
abbrev Bit := ZMod 2

section Split
variable {V : Type} [AddCommGroup V]
def layer (h : V →+ Bit) (s : Set V) (i : Bit) := {x | x ∈ s ∧ h x = i}
def sums (s t : Set V) := {x | ∃ a ∈ s, ∃ b ∈ t, a+b=x}

theorem hullStep (h : V →+ Bit) (s t : Set V) (i : Bit) :
    layer h (s ∪ t) i = layer h s i ∪ layer h t i := by
  ext x
  change ((x ∈ s ∨ x ∈ t) ∧ h x = i) ↔
    (x ∈ s ∧ h x = i) ∨ (x ∈ t ∧ h x = i)
  exact or_and_right

theorem sumStep (h : V →+ Bit) (s t : Set V) (i : Bit) :
    layer h (sums s t) i = ⋃ j : Bit, sums (layer h s j) (layer h t (i-j)) := by
  ext x
  constructor
  · rintro ⟨⟨a,ha,b,hb,rfl⟩,hc⟩
    refine Set.mem_iUnion.mpr ⟨h a, a, ⟨ha,rfl⟩, b, ⟨hb,?_⟩, rfl⟩
    rw [map_add] at hc
    rw [← hc, add_sub_cancel_left]
  · intro hx
    obtain ⟨j,a,⟨ha,hj⟩,b,⟨hb,hk⟩,rfl⟩ := Set.mem_iUnion.mp hx
    exact ⟨⟨a,ha,b,hb,rfl⟩, by rw [map_add,hj,hk,add_sub_cancel]⟩

/-- A top term of each class gives equal support, even if interior. -/
theorem classTie {R : Type} [PartialOrder R] (s : Set V) (h : V →+ Bit)
    (score : V → R) (top : R) (bound : ∀ x ∈ s, score x ≤ top)
    (attain : ∀ i, ∃ x ∈ s, h x = i ∧ score x = top) (i : Bit) :
    IsGreatest (score '' layer h s i) top := by
  obtain ⟨x,hx,hi,ht⟩ := attain i
  refine ⟨⟨x,⟨hx,hi⟩,ht⟩,?_⟩
  rintro _ ⟨v,hv,rfl⟩
  exact bound v hv.1
end Split

/-- At the paired price divide the three strict tests by positive 2d. -/
theorem margins (p j l : ℤ) (hp : p=0 ∨ p=2) :
    ((0 < p-1 ∧ 0 < 2*j-(2*l-1) ∧ 0 < (2*l+1)-2*j) ↔
      p=2 ∧ j=l) ∧
    p-1 ≠ 0 ∧ 2*j-(2*l-1) ≠ 0 ∧ (2*l+1)-2*j ≠ 0 := by omega

section Wall
variable {R : Type} [Field R] [LinearOrder R] [IsStrictOrderedRing R]

theorem pass (z l : R) (hl : 0 < l) (hz : 0 < z+4*l) :
    max (z+4*l) 0 - max (4*l) 0 = z := by
  rw [max_eq_left hz.le, max_eq_left (by linarith : 0 ≤ 4*l)]
  ring

theorem drop (z l : R) (hl : l < 0) (hz : z+4*l < 0) :
    max (z+4*l) 0 - max (4*l) 0 = 0 := by
  rw [max_eq_right hz.le, max_eq_right (by linarith : 4*l ≤ 0), sub_self]

theorem gap (z l : R) (lo : -2 ≤ z) (hi : z ≤ 2) (hl : l ≤ -1 ∨ 1 ≤ l) :
    (l < 0 ∧ z+4*l < 0) ∨ (0 < l ∧ 0 < z+4*l) := by
  rcases hl with h|h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

theorem close (a b c e : R) :
    max (a+e) (c+b) - (b+e) = max (a-b) (c-e) := by
  rcases le_total (a+e) (c+b) with h|h
  · rw [max_eq_right h, max_eq_right (by linarith : a-b ≤ c-e)]
    ring
  · rw [max_eq_left h, max_eq_left (by linarith : c-e ≤ a-b)]
    ring

theorem tagTie (a b z : R) :
    max (2*a) (2*b) + z = a+b+z ↔ a=b := by
  rcases le_total a b with h | h
  · rw [max_eq_right (by linarith : 2*a ≤ 2*b)]
    constructor <;> intro <;> linarith
  · rw [max_eq_left (by linarith : 2*b ≤ 2*a)]
    constructor <;> intro <;> linarith

theorem projected (a b : R) :
    max (max (2*a) (2*b)) (a+b) = max (2*a) (2*b) := by
  apply max_eq_left
  rcases le_total a b with h|h
  · exact le_max_of_le_right (by linarith)
  · exact le_max_of_le_left (by linarith)

/-- A mixture of two tag levels cannot lie on a pure extreme level. -/
theorem tagLevel (p q x y : R) (hp : 0 < p) (hq : 0 < q)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (eq : p*x+q*y=0) : x=0 ∧ y=0 := by
  have ax := mul_nonneg hp.le hx
  have ay := mul_nonneg hq.le hy
  exact ⟨(mul_eq_zero.mp (by linarith : p*x=0)).resolve_left hp.ne',
    (mul_eq_zero.mp (by linarith : q*y=0)).resolve_left hq.ne'⟩
end Wall

theorem first (m c : ℤ) (hc : 2*c = m*(m-1)) :
    m*m-m*(2*m-1)-c*(-2)=0 := by linarith

theorem second (m c : ℤ) : m-m*1-c*0=0 := by ring

theorem hidden (a b : ℤ) (ha : a % 2=0) (hb : b % 2=1) :
    (2*a)%2=0 ∧ (2*b)%2=0 ∧ (a+b)%2=1 := by omega

#print axioms hullStep
#print axioms sumStep
#print axioms classTie
#print axioms margins
#print axioms pass
#print axioms drop
#print axioms gap
#print axioms close
#print axioms tagTie
#print axioms projected
#print axioms tagLevel
#print axioms first
#print axioms second
#print axioms hidden
end Contacts
