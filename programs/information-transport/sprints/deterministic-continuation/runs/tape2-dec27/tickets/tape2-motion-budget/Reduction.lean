import Std

/- Points can be length and seed pairs. Typical is closed under fixed
   intersections and supersets. No conditioning and no intersections over
   infinitely many deciders are needed. -/
namespace Budget

structure Typical (I : Type) where
  ok : (I → Prop) → Prop
  both : ∀ {p q}, ok p → ok q → ok (fun x => p x ∧ q x)
  weaken : ∀ {p q}, ok p → (∀ x, p x → q x) → ok q

structure Bill where
  readY : Nat
  readN : Nat
  yes : Nat
  no : Nat

variable {I M : Type} (typ : Typical I) (B K J : I → Nat)
  (run : M → I → Bill) (future : M → Nat → I → Prop)

/-- Finitely many constant choices in a future certificate may be
    encoded by a natural number. No monotonicity of that code is needed. -/
def alternative :=
  ∀ (m : M) (a : Nat), ∃ c d : Nat, typ.ok (fun x =>
    (run m x).readY ≤ a * B x →
    future m c x ∨ J x ≤ d * max (run m x).yes (run m x).no)

def weighted :=
  ∀ m : M, ∃ d : Nat, typ.ok (fun x =>
    J x ≤ d * (K x * (run m x).readN + (run m x).no))

def rejection :=
  ∀ (m : M) (a : Nat), ∃ d : Nat, typ.ok (fun x =>
    (run m x).readN ≤ a * B x → J x ≤ d * (run m x).no)

/-- Upper bounds of the physical construction, relaxed to one
    common constant. Use packing for a unit cap. -/
def compiler :=
  ∀ m : M, ∃ (l : M) (C : Nat),
    (∀ c, typ.ok (fun x => ¬ future l c x)) ∧
    typ.ok (fun x =>
      (run l x).readY ≤ B x ∧
      (run l x).yes ≤ C * (K x * B x) ∧
      (run l x).no ≤ C * (K x * B x + (K x * (run m x).readN + (run m x).no)))

def large := ∀ c : Nat, typ.ok (fun x => c * (K x * B x) < J x)

def sameRead :=
  ∀ (m : M) (a : Nat), typ.ok (fun x =>
    (run m x).readY ≤ a * B x → (run m x).readN = (run m x).readY)

theorem force (scale : large typ B K J)
    (build : compiler typ B K run future)
    (hyp : alternative typ B J run future) :
    weighted typ K J run := by
  intro m
  obtain ⟨l, C, deny, cost⟩ := build m
  obtain ⟨c, d, alt⟩ := hyp l 1
  refine ⟨2 * (d*C), typ.weaken
    (typ.both (typ.both (deny c) cost) (typ.both alt (scale (2*(d*C))))) ?_⟩
  rintro x ⟨⟨missing, read, yes, no⟩, choice, cheap⟩
  have ok := (choice (by simpa using read)).resolve_left missing
  have upper : max (run l x).yes (run l x).no ≤
      C * (K x * B x + (K x * (run m x).readN + (run m x).no)) :=
    Nat.max_le.mpr ⟨Nat.le_trans yes (Nat.mul_le_mul_left _ (Nat.le_add_right _ _)), no⟩
  have total := Nat.le_trans ok (Nat.mul_le_mul_left d upper)
  rw [← Nat.mul_assoc, Nat.mul_add] at total
  rw [Nat.mul_assoc 2] at cheap ⊢
  omega

theorem removeRead (scale : large typ B K J)
    (hyp : weighted typ K J run) : rejection typ B J run := by
  intro m a
  obtain ⟨d, bound⟩ := hyp m
  refine ⟨2*d, typ.weaken (typ.both bound (scale (2*(d*a)))) ?_⟩
  rintro x ⟨h, small⟩ rd
  have pay := Nat.mul_le_mul_left d (Nat.mul_le_mul_left (K x) rd)
  rw [Nat.mul_left_comm (K x) a, ← Nat.mul_assoc d a] at pay
  rw [Nat.mul_assoc 2] at small ⊢
  rw [Nat.mul_add] at h
  omega

theorem recover (matchRead : sameRead typ B run)
    (hyp : rejection typ B J run) : alternative typ B J run future := by
  intro m a
  obtain ⟨d, no⟩ := hyp m a
  refine ⟨0, d, typ.weaken (typ.both (matchRead m a) no) ?_⟩
  rintro x ⟨equal, costly⟩ cheap
  exact Or.inr (Nat.le_trans (costly (by rw [equal cheap]; exact cheap))
    (Nat.mul_le_mul_left d (Nat.le_max_right _ _)))

theorem equivalent (scale : large typ B K J)
    (build : compiler typ B K run future) (matchRead : sameRead typ B run) :
    alternative typ B J run future ↔ rejection typ B J run :=
  ⟨fun hyp => removeRead typ B K J run scale (force typ B K J run future scale build hyp),
   recover typ B J run future matchRead⟩

#print axioms force
#print axioms removeRead
#print axioms recover
#print axioms equivalent
end Budget
