import Std

/-! The interpolation estimate and the counting of hidden cells are separate.
Here the two experiments use different branches but the very same lifted guard. -/
namespace Unfold

abbrev Word (I : Type) := I → Prop
variable {I J K : Type}

def sub (x y : Word I) := ∀ i, x i → y i
def inc (f : Word I → Prop) := ∀ x y, sub x y → f x → f y
def above (x w : Word I) := sub x w
def outside (y w : Word I) := ¬ sub w y
def armA (g f : Word I → Prop) (w : Word I) := g w ∧ f w
def armB (g f : Word I → Prop) (w : Word I) := g w ∨ f w

theorem trans {x y z : Word I} (a : sub x y) (b : sub y z) : sub x z :=
  fun i h => b i (a i h)

theorem armADrop {x y u v : Word I} {g : Word I → Prop}
    (up : inc g) (uv : sub u v)
    (lo : armA g (above x) u) (hi : ¬ armA g (outside y) v) :
    g u ∧ sub x u ∧ sub v y := by
  refine ⟨lo.1,lo.2,?_⟩
  refine Classical.byContradiction fun bad => ?_
  exact hi ⟨up u v uv lo.1,bad⟩

theorem armBDrop {x y u v : Word I} {g : Word I → Prop}
    (up : inc g) (uv : sub u v)
    (lo : armB g (above x) u) (hi : ¬ armB g (outside y) v) :
    ¬ g v ∧ sub x u ∧ sub v y := by
  have hv : ¬ g v := fun h => hi (.inl h)
  refine ⟨hv,lo.resolve_left (fun h => hv (up u v uv h)),?_⟩
  refine Classical.byContradiction fun bad => ?_
  exact hi (.inr bad)

/-- A common positive computation has ordered queries when the prefix
    replies are ordered. An output reversal needs a drop at such a query. -/
theorem adaptive {n : Nat} (u v : Nat → Word I) (p q : Nat → Prop) (a b : Prop)
    (ordered : ∀ i, i < n → (∀ j, j < i → p j → q j) → sub (u i) (v i))
    (output : (∀ j, j < n → p j → q j) → a → b)
    (yes : a) (no : ¬ b) :
    ∃ i, i < n ∧ sub (u i) (v i) ∧ p i ∧ ¬ q i := by
  classical
  refine Classical.byContradiction fun none => ?_
  apply no
  refine output ?_ yes
  suffices h : ∀ i, i ≤ n → ∀ j, j < i → p j → q j from h n (Nat.le_refl _)
  intro i
  induction i with
  | zero => intro hi j hj; omega
  | succ i ih =>
    intro hi j hj hp
    have prev := ih (by omega)
    by_cases lt : j < i
    · exact prev j lt hp
    · have eq : j = i := by omega
      subst j
      refine Classical.byContradiction fun bad => ?_
      exact none ⟨i, hi, ordered i hi prev, hp, bad⟩

def lift (W A B : Word J → Prop) (z : Word J) :=
  (W z ∧ A z) ∨ (¬ W z ∧ B z)

/-- A common port between the two encodings dictates which frozen
    computation to compare. The other endpoint must be kept encoded. -/
theorem endpoints {W A B A' B' : Word J → Prop} {l z u : Word J}
    (guard : inc W)
    (low : inc (lift W A B)) (high : inc (lift W A' B'))
    (diagL : lift W A B l) (diagU : ¬ lift W A' B' u)
    (lz : sub l z) (zu : sub z u) :
    (¬ W z → B l ∧ ¬ B' z) ∧ (W z → A z ∧ ¬ A' u) := by
  constructor
  · intro miss
    have wl : ¬ W l := fun h => miss (guard l z lz h)
    have bl := (diagL.resolve_left (fun h => wl h.1)).2
    exact ⟨bl,fun h => diagU (high z u zu (Or.inr ⟨miss,h⟩))⟩
  · intro hit
    have az := ((low l z lz diagL).resolve_right (fun h => h.1 hit)).2
    exact ⟨az,fun h => diagU (Or.inl ⟨guard z u zu hit,h⟩)⟩

theorem witness {H : Word K → Prop} {g t : Word K}
    (up : inc H) (yes : H t) (no : ¬ H g) : ∃ e, t e ∧ ¬ g e := by
  classical
  refine Classical.byContradiction fun bad => ?_
  apply no
  refine up t g ?_ yes
  exact fun e h => Classical.byContradiction (fun f => bad ⟨e,h,f⟩)

#print axioms armADrop
#print axioms armBDrop
#print axioms adaptive
#print axioms endpoints
#print axioms witness
end Unfold
