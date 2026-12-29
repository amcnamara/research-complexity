/- Centred composition discrepancies and a completion on consistent labels. -/
import Init
set_option autoImplicit false

namespace Extra.Flags

abbrev Word (I : Type) := I → Bool
abbrev Label (I : Type) := Word I × Word I × Word I
variable {I : Type}

def zero : Word I := fun _ => false
def add (x y : Word I) : Word I := fun i => xor (x i) (y i)

@[simp] theorem cancel (x y : Word I) : add (add x y) y = x := by
  funext i
  simp [add]

@[simp] theorem self (x : Word I) : add x x = zero := by
  funext i
  simp [add, zero]

@[simp] theorem clean (x : Word I) : add zero x = x := by
  funext i
  simp [add, zero]

def discrepancy (f : Word I → Word I) (x : Word I) : Word I := add (f x) x
def flag (f : Word I → Word I) (x : Word I) : Word I :=
  add (discrepancy f x) (discrepancy f zero)

theorem match_flag (f : Word I → Word I) (x : Word I) :
    flag f x = discrepancy f zero ↔ f x = x := by
  constructor
  · intro h
    have d : discrepancy f x = zero := by
      have e := congrArg (fun v => add v (discrepancy f zero)) h
      simpa [flag] using e
    have e := congrArg (fun v => add v x) d
    simpa [discrepancy] using e
  · intro h
    simp [flag, discrepancy, h]

variable (g h : Word I → Word I)

def change (p : Label I) : Label I :=
  (p.1, add p.2.1 (flag g p.1), add p.2.2 (flag h p.1))

theorem involution (p : Label I) : change g h (change g h p) = p := by
  simp [change]

theorem fixes : change g h (zero, zero, zero) = (zero, zero, zero) := by
  simp [change, flag]

def answer (x : Word I) : Prop :=
  x ≠ zero ∧ ((g x = x ∧ h x ≠ x) ∨ (g x ≠ x ∧ h x = x))

def scan (p : Label I) : Prop :=
  p.1 ≠ zero ∧ ((p.2.1 = discrepancy g zero ∧ p.2.2 ≠ discrepancy h zero) ∨
                 (p.2.1 ≠ discrepancy g zero ∧ p.2.2 = discrepancy h zero))

theorem consistent (x : Word I) :
    scan g h (change g h (x, zero, zero)) ↔ answer g h x := by
  simp [change, scan, answer, Ne, match_flag]

theorem exact_image (p : Label I) :
    (∃ x, answer g h x ∧ change g h (x, zero, zero) = p) ↔
    scan g h p ∧ p.2.1 = flag g p.1 ∧ p.2.2 = flag h p.1 := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact ⟨(consistent g h x).mpr hx, by simp [change], by simp [change]⟩
  · rintro ⟨ok, fst, snd⟩
    have same : change g h (p.1, zero, zero) = p := by
      simp [change, ← fst, ← snd]
    refine ⟨p.1, (consistent g h p.1).mp ?_, same⟩
    rwa [same]

theorem false_positive (x v : Word I) (nz : x ≠ zero) (internal : h x = x)
    (bad : v ≠ discrepancy h zero) :
    let p : Label I := (x, discrepancy g zero, v)
    scan g h p ∧ ¬ ∃ u, answer g h u ∧ change g h (u, zero, zero) = p := by
  dsimp only
  refine ⟨⟨nz, Or.inl ⟨rfl, bad⟩⟩, ?_⟩
  intro accepted
  have eq : v = flag h x := ((exact_image g h _).mp accepted).2.2
  exact bad (eq.trans ((match_flag h x).mpr internal))

#print axioms match_flag
#print axioms involution
#print axioms fixes
#print axioms consistent
#print axioms exact_image
#print axioms false_positive
end Extra.Flags
