import Std

/- A row is an AND of two-bit disjunctions. The proofs even allow repeated
original bit labels. Gates, finite enumeration and sizes are separate. -/
namespace Mixed

abbrev Word (K : Type) := K → Prop
def sub {K : Type} (x y : Word K) := ∀ k, x k → y k

variable {K I : Type} {J : I → Type}

abbrev Labels (K I : Type) (J : I → Type) := (i : I) → J i → Bool → K
abbrev Mask (I : Type) (J : I → Type) := (i : I) → Option (J i)
abbrev Lists (I : Type) (J : I → Type) := (i : I) → (J i → Prop) → Prop

variable (a : Labels K I J) (A B : Word K → Prop)

def occupied (x : Word K) (i : I) (j : J i) := ∃ b, x (a i j b)
def full (x : Word K) (i : I) := ∀ j, occupied a x i j
def guard (x : Word K) := ∃ i, full a x i
def output (x : Word K) := A x ∨ (B x ∧ ¬ guard a x)

def force (x : Word K) (i : I) (t : J i → Prop) (σ : J i → Bool) : Word K :=
  fun k => x k ∨ ∃ j, t j ∧ a i j (σ j) = k

def outside (x : Word K) (i : I) (t : J i → Prop) :=
  ∀ j, ¬ t j → occupied a x i j

def test (L : Lists I J) (x : Word K) (i : I) :=
  ∃ t, L i t ∧ outside a x i t ∧ ∀ σ, A (force a x i t σ)

def erase (x : Word K) (m : Mask I J) : Word K :=
  fun k => x k ∧ ¬ ∃ i j b, m i = some j ∧ a i j b = k

def valid (L : Lists I J) (x : Word K) (m : Mask I J) :=
  (∀ i, m i = none → ∃ t, L i t ∧ outside a x i t) ∧
  ∀ i j, m i = some j → ¬ occupied a x i j

def combine (L : Lists I J) (family : Mask I J → Prop) (x : Word K) :=
  A x ∨ ∃ m, family m ∧ B (erase a x m) ∧ ∀ i, m i = none → test a A L x i

theorem onHigh (x : Word K) (h : guard a x) :
    output a A B x ↔ A x :=
  ⟨fun e => e.elim id (fun u => False.elim (u.2 h)), Or.inl⟩

theorem forcePass (L : Lists I J) (x : Word K) (i : I)
    (rising : ∀ u v, sub u v → output a A B u → output a A B v)
    (yes : output a A B x)
    (near : ∃ t, L i t ∧ outside a x i t) : test a A L x i := by
  obtain ⟨t,ht,out⟩ := near
  refine ⟨t,ht,out,fun σ => ?_⟩
  have high : guard a (force a x i t σ) := by
    refine ⟨i,fun j => ?_⟩
    by_cases hj : t j
    · exact ⟨σ j,Or.inr ⟨j,hj,rfl⟩⟩
    · obtain ⟨b,hb⟩ := out j hj
      exact ⟨b,Or.inl hb⟩
  exact (onHigh a A B _ high).mp (rising x _ (fun _ h => Or.inl h) yes)

theorem forceSound (L : Lists I J) (x : Word K) (i : I)
    (hi : full a x i) (h : test a A L x i) : A x := by
  obtain ⟨_,_,_,check⟩ := h
  let σ : J i → Bool := fun j => Classical.choose (hi j)
  have hσ : ∀ j, x (a i j (σ j)) := fun j => Classical.choose_spec (hi j)
  have eq : ∀ t, force a x i t σ = x := by
    intro t
    funext k
    apply propext
    refine ⟨?_,Or.inl⟩
    rintro (p | ⟨j,_,rfl⟩)
    · exact p
    · exact hσ j
  have yes := check σ
  rwa [eq] at yes

theorem cleared (x : Word K) (m : Mask I J) (i : I)
    (h : full a (erase a x m) i) : m i = none ∧ full a x i := by
  constructor
  · cases e : m i with
    | none => rfl
    | some j =>
      obtain ⟨b,_,nb⟩ := h j
      exact False.elim (nb ⟨i,j,b,e,rfl⟩)
  · intro j
    obtain ⟨b,hb,_⟩ := h j
    exact ⟨b,hb⟩

theorem mixed (L : Lists I J) (family : Mask I J → Prop)
    (rising : ∀ u v, sub u v → output a A B u → output a A B v)
    (cover : ∀ x, ¬ guard a x → ∃ m, family m ∧ valid a L x m)
    (x : Word K) :
    output a A B x ↔ combine a A B L family x := by
  constructor
  · intro yes
    rcases yes with hx | ⟨hb,lo⟩
    · exact Or.inl hx
    obtain ⟨m,hm,skip,drop⟩ := cover x lo
    have eq : erase a x m = x := by
      funext k
      apply propext
      refine ⟨And.left,fun h => ⟨h,?_⟩⟩
      rintro ⟨i,j,b,e,rfl⟩
      exact drop i j e ⟨b,h⟩
    refine Or.inr ⟨m,hm,eq.symm ▸ hb,fun i e => ?_⟩
    exact forcePass a A B L x i rising (Or.inr ⟨hb,lo⟩) (skip i e)
  · rintro (hx | ⟨m,_,hb,tests⟩)
    · exact Or.inl hx
    by_cases hi : guard a (erase a x m)
    · obtain ⟨i,f⟩ := hi
      obtain ⟨e,g⟩ := cleared a x m i f
      exact Or.inl (forceSound a A L x i g (tests i e))
    · exact rising _ x (fun _ h => h.1) (Or.inr ⟨hb,hi⟩)

#print axioms forcePass
#print axioms forceSound
#print axioms cleared
#print axioms mixed
end Mixed
