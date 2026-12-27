import Std

/- An exact accepting transcript stays fixed under crossing its two inputs.
   The side functions can depend on every earlier digit. In a mixed AND
   (resp. OR), stop when the left value is false (resp. true). -/
namespace MergeCut
inductive Digit where
  | stop
  | bit (b : Bool)
  deriving DecidableEq

inductive Query (A B : Type) where
  | left (f : A → Bool)
  | right (g : B → Bool)
  | mixed (stoppingValue : Bool) (f : A → Bool) (g : B → Bool)

variable {A B : Type}

def Query.emit : Query A B → A → B → Digit
  | .left f, a, _ => .bit (f a)
  | .right g, _, b => .bit (g b)
  | .mixed s f g, a, b => if f a = s then .stop else .bit (g b)

def decode (s : Bool) : Digit → Bool
  | .stop => s
  | .bit b => b

theorem mixedGate (f : A → Bool) (g : B → Bool) (a : A) (b : B) :
    decode false ((Query.mixed false f g).emit a b) = (f a && g b) ∧
    decode true ((Query.mixed true f g).emit a b) = (f a || g b) := by
  cases h : f a <;> simp [Query.emit, decode, h]

theorem Query.cross (q : Query A B) {a a' : A} {b b' : B}
    (h : q.emit a b = q.emit a' b') : q.emit a b' = q.emit a b := by
  cases q with
  | left => rfl
  | right => exact h.symm
  | mixed s f g =>
    by_cases ha : f a = s
    · simp [emit, ha]
    · by_cases ha' : f a' = s
      · simp [emit, ha, ha'] at h
      · simpa [emit, ha, ha'] using h.symm

inductive Output (A B : Type) where
  | left (f : A → Bool)
  | right (g : B → Bool)

def Output.eval : Output A B → A → B → Bool
  | .left f, a, _ => f a
  | .right g, _, b => g b

structure Protocol (A B : Type) where
  query : List Digit → Query A B
  out : List Digit → Output A B

namespace Protocol
variable (p : Protocol A B)

/-- Histories are stored with the newest digit at the head. -/
def trace : Nat → A → B → List Digit
  | 0, _, _ => []
  | n + 1, a, b =>
    let t := trace n a b
    (p.query t).emit a b :: t

theorem sameTrace {a a' : A} {b b' : B} (n : Nat)
    (h : p.trace n a b = p.trace n a' b') :
    p.trace n a b' = p.trace n a b := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [trace, List.cons.injEq] at h
    have he := h.1
    rw [← h.2] at he
    simp only [trace, ih h.2, Query.cross _ he]

def accepts (n : Nat) (a : A) (b : B) : Prop :=
  (p.out (p.trace n a b)).eval a b = true

/-- The final private decision need not add a digit to the public trace. -/
theorem splice {a a' : A} {b b' : B} {n : Nat}
    (h : p.trace n a b = p.trace n a' b')
    (hab : p.accepts n a b) (hab' : p.accepts n a' b') :
    p.trace n a b' = p.trace n a b ∧ p.accepts n a b' := by
  have hc := p.sameTrace n h
  refine ⟨hc, ?_⟩
  unfold accepts at *
  rw [← h] at hab'
  rw [hc]
  cases hq : p.out (p.trace n a b) with
  | left f => rw [hq] at hab; exact hab
  | right g => rw [hq] at hab'; exact hab'

/-- On a nonempty accepting trace, the two projected sets multiply exactly. -/
theorem rectangle (n : Nat) (t : List Digit) (a : A) (b : B) :
    (p.trace n a b = t ∧ p.accepts n a b) ↔
    (∃ y, p.trace n a y = t ∧ p.accepts n a y) ∧
    (∃ x, p.trace n x b = t ∧ p.accepts n x b) := by
  constructor
  · intro h
    exact ⟨⟨b,h⟩, ⟨a,h⟩⟩
  · rintro ⟨⟨y,hy,ay⟩, ⟨x,hx,xb⟩⟩
    obtain ⟨h,ab⟩ := p.splice (hy.trans hx.symm) ay xb
    exact ⟨h.trans hy,ab⟩

/-- Any identity submatrix injects its diagonal into the traces.
    Neither side has to use a particular encoding of the index. -/
theorem separates {I : Type} {n : Nat} (row : I → A) (col : I → B)
    (diag : ∀ i j, p.accepts n (row i) (col j) ↔ i = j)
    {i j : I} (h : p.trace n (row i) (col i) = p.trace n (row j) (col j)) :
    i = j :=
  (diag i j).mp (p.splice h ((diag i i).mpr rfl) ((diag j j).mpr rfl)).2

end Protocol
#print axioms mixedGate
#print axioms Query.cross
#print axioms Protocol.sameTrace
#print axioms Protocol.splice
#print axioms Protocol.rectangle
#print axioms Protocol.separates
end MergeCut
