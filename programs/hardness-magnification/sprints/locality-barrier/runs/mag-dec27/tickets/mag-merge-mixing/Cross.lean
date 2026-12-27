import Std

/- Restrict two nonadjacent blocks to a common set of variable suffixes.
   Constant raw pins are absorbed into gate functions. Internal gates may
   use every earlier answer, even answers not charged in the short trace. -/
namespace Mixing
variable {W : Type}

abbrev Bits := List Bool

inductive Gate (W : Type)
  | internal (f : Bits → Bool)
  | left (f : Bits → W → Bool)
  | right (f : Bits → W → Bool)

def width : List (Gate W) → Nat
  | [] => 0
  | .internal _ :: gs => width gs
  | .left _ :: gs => width gs + 1
  | .right _ :: gs => width gs + 1

/-- The list ends with the first gate. The first component stores every
    answer. The second component records just direct reads. -/
def run (x y : W) : List (Gate W) → Bits × Bits
  | [] => ([], [])
  | g :: gs =>
    let (a,z) := run x y gs
    match g with
    | .internal f => (f a :: a, z)
    | .left f => (f a x :: a, f a x :: z)
    | .right f => (f a y :: a, f a y :: z)

theorem length (x y : W) (gs : List (Gate W)) :
    (run x y gs).2.length = width gs := by
  induction gs with
  | nil => rfl
  | cons g gs ih => cases g <;> simp [run, width, ih]

/-- Equal shortened traces on two inputs force the entire state on
    their ordered cross, including paths with interaction. -/
theorem cross (x y u v : W) (gs : List (Gate W))
    (h : (run x y gs).2 = (run u v gs).2) :
    run x y gs = run u v gs ∧ run x v gs = run x y gs := by
  induction gs with
  | nil => exact ⟨rfl, rfl⟩
  | cons g gs ih =>
    cases g with
    | internal f =>
      simp only [run] at h
      obtain ⟨eq, mix⟩ := ih h
      simp only [run, mix, eq, and_self]
    | left f =>
      simp only [run, List.cons.injEq] at h
      obtain ⟨eq, mix⟩ := ih h.2
      have out := h.1
      rw [eq] at out
      simp [run, mix, eq, out]
    | right f =>
      simp only [run, List.cons.injEq] at h
      obtain ⟨eq, mix⟩ := ih h.2
      have out := h.1
      rw [eq] at out
      simp [run, mix, eq, out]

theorem diagonal (gs : List (Gate W)) (decideFrom : Bits → Bool)
    (yes : W → W → Prop)
    (exactOn : ∀ x y, yes x y ↔ decideFrom (run x y gs).1 = true)
    (diag : ∀ x, yes x x) (x y : W)
    (eq : (run x x gs).2 = (run y y gs).2) : yes x y := by
  apply (exactOn x y).mpr
  rw [(cross x x y y gs eq).2]
  exact (exactOn x x).mp (diag x)

/-- Sum over all binary transcripts, including impossible transcripts. -/
def mass : Nat → (Bits → Nat) → Nat
  | 0, c => c []
  | k+1, c => mass k (fun z => c (false :: z)) + mass k (fun z => c (true :: z))

private theorem pair (a b : Nat) : (a + b)*(a + b) ≤ 2*(a*a + b*b) := by
  suffices h : a*b + a*b ≤ a*a + b*b by
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm b a]
    omega
  rcases Nat.le_total a b with h|h
  · obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm c a]
    omega
  · obtain ⟨c,rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.add_mul, Nat.mul_add, Nat.mul_comm c b]
    omega

theorem squares (k : Nat) (c : Bits → Nat) :
    mass k c * mass k c ≤ 2^k * mass k (fun z => c z * c z) := by
  induction k generalizing c with
  | zero => simp [mass]
  | succ k ih =>
    have u := ih (fun z => c (false :: z))
    have v := ih (fun z => c (true :: z))
    simp only [mass]
    apply Nat.le_trans (pair _ _)
    rw [Nat.pow_succ, Nat.mul_comm (2^k) 2, Nat.mul_assoc, Nat.mul_add (2^k)]
    exact Nat.mul_le_mul_left 2 (Nat.add_le_add u v)

#print axioms length
#print axioms cross
#print axioms diagonal
#print axioms squares
end Mixing
