import Std

/- Nonnegative width with a fixed supply of free row functions and d further
   shared row functions. Specialize K to the reals. The entries of the d
   functions and their expansion coefficients may have either sign. -/
namespace FactorTransport

variable {K X Y A B : Type} [Zero K] [Add K] [Mul K] [LE K]

def nn (f : X → K) : Prop := ∀ x, 0 ≤ f x

def combine : (n : Nat) → (Fin n → X → K) → (Fin n → K) → X → K
  | 0, _, _ => fun _ => 0
  | n+1, f, c => fun x =>
      f 0 x * c 0 + combine n (fun i => f i.succ) (fun i => c i.succ) x

def Fits (M : X → Y → K) (free : (X → K) → Prop) (r d : Nat) : Prop :=
  ∃ (u : Fin r → X → K) (v : Y → Fin r → K) (extra : Fin d → X → K),
    (∀ i, nn (u i)) ∧ (∀ y, nn (v y)) ∧
    (∀ y, (fun x => M x y) = combine r u (v y)) ∧
    ∀ i, ∃ (f : X → K) (c : Fin d → K), free f ∧
      u i = fun x => f x + combine d extra c x

/-- The assumptions on row averaging, including linearity for signed features. -/
structure PositiveMap (K X A : Type) [Zero K] [Add K] [Mul K] [LE K] where
  act : (X → K) → A → K
  zero : act (fun _ => 0) = fun _ => 0
  add : ∀ f g, act (fun x => f x + g x) = fun a => act f a + act g a
  scale : ∀ f c, act (fun x => f x * c) = fun a => act f a * c
  pos : ∀ f, nn f → nn (act f)

theorem PositiveMap.combination (T : PositiveMap K X A)
    (n : Nat) (f : Fin n → X → K) (c : Fin n → K) :
    T.act (combine n f c) = combine n (fun i => T.act (f i)) c := by
  induction n with
  | zero => exact T.zero
  | succ n ih =>
    rw [combine, combine, T.add, T.scale, ih]

/-- Apply a positive linear map on rows, and select columns with repetitions. -/
theorem changeRows (T : PositiveMap K X A) (s : B → Y)
    {M : X → Y → K} {N : A → B → K}
    {F : (X → K) → Prop} {D : (A → K) → Prop}
    (maps : ∀ f, F f → D (T.act f))
    (columns : ∀ b, T.act (fun x => M x (s b)) = fun a => N a b)
    {r d : Nat} (h : Fits M F r d) : Fits N D r d := by
  obtain ⟨u, v, extra, hu, hv, prod, expand⟩ := h
  refine ⟨fun i => T.act (u i), fun b => v (s b), fun j => T.act (extra j),
    fun i => T.pos _ (hu i), fun b => hv (s b), ?_, ?_⟩
  · intro b
    rw [← columns b, prod, T.combination]
  · intro i
    obtain ⟨f, c, free, e⟩ := expand i
    refine ⟨T.act f, c, maps f free, ?_⟩
    dsimp only
    rw [e, T.add, T.combination]

def pull (p : X → A) : PositiveMap K A X where
  act f x := f (p x)
  zero := rfl
  add _ _ := rfl
  scale _ _ := rfl
  pos _ h x := h (p x)

/-- A section on columns and an averaging retraction on row functions give
    exact equivalence, provided the free functions transport both ways. -/
theorem fits_pullback_iff (P : A → B → K) (p : X → A) (q : Y → B)
    (s : B → Y) (hs : ∀ b, q (s b) = b)
    (T : PositiveMap K X A) (retract : ∀ f, T.act (fun x => f (p x)) = f)
    (F : (X → K) → Prop) (D : (A → K) → Prop)
    (down : ∀ f, F f → D (T.act f)) (up : ∀ g, D g → F (fun x => g (p x)))
    (r d : Nat) :
    Fits (fun x y => P (p x) (q y)) F r d ↔ Fits P D r d := by
  constructor
  · apply changeRows T s down
    intro b
    rw [hs]
    exact retract (fun a => P a b)
  · exact changeRows (pull p) q up (fun _ => rfl)

#print axioms fits_pullback_iff
end FactorTransport
