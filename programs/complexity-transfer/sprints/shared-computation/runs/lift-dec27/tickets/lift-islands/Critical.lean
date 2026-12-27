import Std

/-! The separator recursion and scale grouping use integer coordinates. -/
namespace Critical

/-- An aligned time slab in the middle, away from the ultimate root. -/
theorem away {a b z h : Nat} (hp : 0 < h) (room : a + 7*h ≤ b) :
    ∃ j, a ≤ j*h ∧ (j+1)*h ≤ b ∧ ((j+1)*h + h ≤ z ∨ z+h ≤ j*h) := by
  have align (x : Nat) : x ≤ (x/h + 1)*h ∧ (x/h + 1)*h ≤ x+h := by
    have lo := Nat.div_add_mod x h
    have hi := Nat.mod_lt x hp
    rw [Nat.mul_comm h (x / h)] at lo
    rw [Nat.add_mul, Nat.one_mul]
    omega
  by_cases left : a + 3*h ≤ z
  · obtain ⟨hl,hu⟩ := align a
    refine ⟨a/h + 1,hl,?_⟩
    rw [Nat.add_mul (a/h + 1) 1, Nat.one_mul]
    omega
  obtain ⟨hl,hu⟩ := align (a+4*h)
  refine ⟨(a+4*h)/h + 1,by omega,?_⟩
  rw [Nat.add_mul ((a+4*h)/h + 1) 1, Nat.one_mul]
  omega

theorem middle {t L h : Nat} (pos : 0 < h) (lo : 24*h ≤ L) (hi : L < 48*h) :
    t + (L+2)/3 + 7*h ≤ t + (2*L)/3 ∧ t+L ≤ t + 50*h := by omega

/-- In two cuts the new height drops below the current scale. -/
theorem drop {L L' L'' h : Nat} (hi : L < 48*h)
    (cut : 3*L' ≤ 2*L) (cut' : 3*L'' ≤ 2*L') : L'' < 24*h := by omega

/-- A class within a dyadic bucket decays geometrically in its threshold. -/
theorem decay {k l W V R : Nat} (p : 0 < W)
    (lo : R ≤ k*W) (hi : l*V < 2*R) (grow : 4*W ≤ V) : 2*l ≤ k := by
  have h : 2*((2*l)*W) ≤ l*V := by
    calc
      2*((2*l)*W) = l*((2*2)*W) := by ac_rfl
      _ ≤ l*V := Nat.mul_le_mul_left _ grow
  apply Nat.le_of_mul_le_mul_right _ p
  omega

def halves : Nat → List Nat → Prop
  | _, [] => True
  | k, l :: ls => 2*l ≤ k ∧ halves l ls

theorem mass (k : Nat) (ls : List Nat) (h : halves k ls) : (k::ls).sum ≤ 2*k := by
  induction ls generalizing k with
  | nil => simp; omega
  | cons l ls ih =>
    obtain ⟨le,tail⟩ := h
    have hsum := ih l tail
    rw [List.sum_cons]
    omega

theorem disjoint {s t x : Nat} (p : 0 < s) (sep : 4*s ≤ t)
    (left : 2*x ≤ s) (right : t ≤ 4*x) : False := by omega

#print axioms away
#print axioms middle
#print axioms drop
#print axioms decay
#print axioms mass
#print axioms disjoint
end Critical
