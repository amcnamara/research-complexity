import Std

/- Quantifiers adapted from the timing budget's Reduction.lean. Here the
   hypothesis measures total time and can apply to a restricted class.
   The necessary inequality applies to EVERY input machine. -/
namespace Total

structure Typical (I : Type) where
  ok : (I → Prop) → Prop
  both : ∀ {p q}, ok p → ok q → ok (fun x => p x ∧ q x)
  weaken : ∀ {p q}, ok p → (∀ x, p x → q x) → ok q

structure Times where
  setup : Nat
  readY : Nat
  readN : Nat
  retN : Nat
  totalY : Nat
  totalN : Nat
  part : retN ≤ totalN

variable {I M : Type} (t : Typical I) (n B K J : I → Nat)
  (run : M → I → Times) (scope : M → Prop)
  (future : M → Nat → I → Prop)

def bill (m : M) (x : I) :=
  n x * (run m x).setup + K x * (run m x).readN + (run m x).retN

def viaReplay :=
  ∀ m : M, ∃ l : M, ∃ C : Nat, scope l ∧
    (∀ c, t.ok (fun x => ¬ future l c x)) ∧ t.ok (fun x =>
      (run l x).readY ≤ B x ∧
      (run l x).totalY ≤ C * (K x * B x) ∧
      (run l x).totalN ≤ C * (K x * B x + bill n K run m x))

def alternative :=
  ∀ m : M, scope m → ∀ a : Nat, ∃ c d : Nat,
    t.ok (fun x => (run m x).readY ≤ a * B x →
      future m c x ∨ J x ≤ d * max (run m x).totalY (run m x).totalN)

def necessary :=
  ∀ m : M, ∃ d : Nat, t.ok (fun x => J x ≤ d * bill n K run m x)

def pure :=
  ∀ m : M, scope m → ∀ a : Nat, ∃ d : Nat,
    t.ok (fun x => (run m x).readN ≤ a * B x → J x ≤ d * (run m x).retN)

def large := ∀ c, t.ok (fun x => c * (K x * B x) < J x)

def small :=
  ∀ m : M, scope m → ∀ c, t.ok (fun x => c * (n x * (run m x).setup) < J x)

def matched :=
  ∀ m : M, scope m → ∀ a : Nat,
    t.ok (fun x => (run m x).readY ≤ a * B x → (run m x).readN = (run m x).readY)

theorem force (price : large t B K J)
    (build : viaReplay t n B K run scope future)
    (alt : alternative t B J run scope future) :
    necessary t n K J run := by
  intro m
  obtain ⟨l, C, allowed, deny, cost⟩ := build m
  obtain ⟨c, d, either⟩ := alt l allowed 1
  refine ⟨2*(d*C), t.weaken
    (t.both (t.both (deny c) cost) (t.both either (price (2*(d*C))))) ?_⟩
  rintro x ⟨⟨none, cheap, yes, no⟩, choice, scale⟩
  have pay := (choice (by simpa using cheap)).resolve_left none
  have high : max (run l x).totalY (run l x).totalN ≤
      C * (K x * B x + bill n K run m x) :=
    Nat.max_le.mpr ⟨Nat.le_trans yes (Nat.mul_le_mul_left _ (Nat.le_add_right _ _)), no⟩
  have low := Nat.le_trans pay (Nat.mul_le_mul_left d high)
  rw [← Nat.mul_assoc, Nat.mul_add] at low
  rw [Nat.mul_assoc 2] at scale ⊢
  omega

theorem strip (price : large t B K J) (early : small t n J run scope)
    (all : necessary t n K J run) : pure t B J run scope := by
  intro m allowed a
  obtain ⟨d, bound⟩ := all m
  refine ⟨2*d, t.weaken
    (t.both bound (t.both (early m allowed (4*d)) (price (4*(d*a))))) ?_⟩
  rintro x ⟨pay, setup, cost⟩ rd
  have read := Nat.mul_le_mul_left d (Nat.mul_le_mul_left (K x) rd)
  rw [Nat.mul_left_comm (K x) a, ← Nat.mul_assoc d a] at read
  unfold bill at pay
  rw [Nat.mul_add, Nat.mul_add] at pay
  rw [Nat.mul_assoc 4] at setup cost
  rw [Nat.mul_assoc 2]
  omega

theorem sufficesNO (agree : matched t B run scope) (reject : pure t B J run scope) :
    alternative t B J run scope future := by
  intro m allowed a
  obtain ⟨d, pay⟩ := reject m allowed a
  refine ⟨0, d, t.weaken (t.both (agree m allowed a) pay) ?_⟩
  rintro x ⟨eq, h⟩ cheap
  have here := h (by rw [eq cheap]; exact cheap)
  exact Or.inr (Nat.le_trans here (Nat.mul_le_mul_left _
    (Nat.le_trans (run m x).part (Nat.le_max_right _ _))))

theorem equivalent (price : large t B K J) (early : small t n J run scope)
    (build : viaReplay t n B K run scope future) (agree : matched t B run scope) :
    alternative t B J run scope future ↔ pure t B J run scope :=
  ⟨fun h => strip t n B K J run scope price early
      (force t n B K J run scope future price build h),
    sufficesNO t B J run scope future agree⟩

#print axioms force
#print axioms strip
#print axioms sufficesNO
#print axioms equivalent
end Total
