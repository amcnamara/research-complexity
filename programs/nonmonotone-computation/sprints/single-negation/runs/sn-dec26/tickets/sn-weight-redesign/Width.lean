import Std

/- Deterministic parts of the extraction. Predicates denote Boolean bits.
   In particular g is defined on all words, independently of the encoder. -/
namespace WeightRedesign

variable {X I R : Type}

def Below (a b : I → Prop) := ∀ i, a i → b i
def Positive (g : (I → Prop) → Prop) :=
  ∀ a b, Below a b → g a → g b

def Win (A B f : X → Prop) (x : X) := ¬ A x ∧ B x ∧ f x
def Lose (A B f : X → Prop) (x : X) := ¬ A x ∧ B x ∧ ¬ f x

theorem combine {A B f T : X → Prop}
    (lower : ∀ x, A x → f x) (upper : ∀ x, f x → B x)
    (yes : ∀ x, Win A B f x → T x) (no : ∀ x, Lose A B f x → ¬ T x)
    (x : X) : f x ↔ A x ∨ (B x ∧ T x) := by
  constructor
  · intro fx
    by_cases ax : A x
    · exact .inl ax
    · exact .inr ⟨upper x fx, yes x ⟨ax, upper x fx, fx⟩⟩
  · rintro (ax | ⟨bx, tx⟩)
    · exact lower x ax
    · by_cases fx : f x
      · exact fx
      · exact (no x ⟨fun ax => fx (lower x ax), bx, fx⟩ tx).elim

/-- (10). Equality of patterns is only used to assign a winner.
    Only a positive comparison to a fixed pattern occurs in the formula. -/
theorem assignedRows {A B f : X → Prop} {P : X → I → Prop}
    {g : (I → Prop) → Prop} (pos : Positive g) (exactP : ∀ x, g (P x) ↔ f x)
    (lower : ∀ x, A x → f x) (upper : ∀ x, f x → B x)
    (W : X → R → Prop) (Q : (R → Prop) → X → I → Prop)
    (up : ∀ x, Win A B f x → Below (P x) (Q (W x) x))
    (down : ∀ x, Lose A B f x → ∀ w,
      (∃ y, Win A B f y ∧ W y = w) → Below w (W x) → Below (Q w x) (P x))
    (x : X) :
    f x ↔ A x ∨ (B x ∧ ∃ w, (∃ y, Win A B f y ∧ W y = w) ∧
      Below w (W x) ∧ g (Q w x)) := by
  apply combine lower upper
  · intro y hy
    exact ⟨W y, ⟨y, hy, rfl⟩, (fun _ a => a),
      pos _ _ (up y hy) ((exactP y).mpr hy.2.2)⟩
  · rintro z hz ⟨w,hw,pass,accept⟩
    exact hz.2.2 ((exactP z).mp (pos _ _ (down z hz w hw pass) accept))

/-- At a fixed set of groups, a cheap word Q can supply all easy ones
    and even ones with only local short witnesses. An accepted support
    needs no particular values on the other bits. -/
theorem fixedSupport {P Q : X → I → Prop} {g : (I → Prop) → Prop}
    (pos : Positive g) {mask : X → Prop} {Z : X → Prop}
    (safeP : ∀ z, Z z → ¬ g (P z))
    (down : ∀ z, Z z → mask z → Below (Q z) (P z))
    (y : X) (pass : mask y) (support : I → Prop)
    (uses : Below support (Q y)) (accept : g support) :
    (mask y ∧ g (Q y)) ∧ (∀ z, Z z → ¬ (mask z ∧ g (Q z))) := by
  refine ⟨⟨pass, pos _ _ uses accept⟩, ?_⟩
  rintro z hz ⟨m, ok⟩
  exact safeP z hz (pos _ _ (down z hz m) ok)

/-- A low and a high cofactor for the same encoder need only agree
    in the indicated directions on each live side. -/
theorem residual {A B f : X → Prop} {P lo hi : X → I → Prop}
    {g K L U : (I → Prop) → Prop} (pos : Positive g)
    (exactP : ∀ x, g (P x) ↔ f x)
    (lower : ∀ x, A x → f x) (upper : ∀ x, f x → B x)
    (yes : ∀ x, Win A B f x → Below (P x) (lo x) ∧ Below (P x) (hi x))
    (no : ∀ x, Lose A B f x → Below (lo x) (P x) ∧ Below (hi x) (P x))
    (lowClip : ∀ a, L a ↔ g a ∨ K a) (highClip : ∀ a, U a ↔ g a ∧ K a)
    (T : X → Prop)
    (winLow : ∀ x, Win A B f x → ¬ K (hi x) → T x)
    (loseHigh : ∀ x, Lose A B f x → K (lo x) → ¬ T x)
    (x : X) :
    f x ↔ A x ∨ (B x ∧ (U (hi x) ∨ (L (lo x) ∧ T x))) := by
  apply combine lower upper
  · intro y hy
    have ok := (exactP y).mpr hy.2.2
    by_cases k : K (hi y)
    · exact .inl ((highClip _).mpr ⟨pos _ _ (yes y hy).2 ok, k⟩)
    · exact .inr ⟨(lowClip _).mpr (.inl (pos _ _ (yes y hy).1 ok)), winLow y hy k⟩
  · intro z hz bad
    have reject : ¬ g (P z) := fun h => hz.2.2 ((exactP z).mp h)
    rcases bad with hu | ⟨hl, ht⟩
    · exact reject (pos _ _ (no z hz).2 ((highClip _).mp hu).1)
    · rcases (lowClip _).mp hl with accept | k
      · exact reject (pos _ _ (no z hz).1 accept)
      · exact loseHigh z hz k ht

/-- Even an adaptive mixture of interventions between the extremal
    words leaves the threshold unchanged on both residual sides. -/
theorem stable {K : (I → Prop) → Prop} (pos : Positive K)
    {a b q : I → Prop} (l : Below a q) (u : Below q b) :
    (¬ K b → ¬ K q) ∧ (K a → K q) :=
  ⟨fun nb t => nb (pos _ _ u t), pos _ _ l⟩

#print axioms assignedRows
#print axioms fixedSupport
#print axioms residual
#print axioms stable
end WeightRedesign
