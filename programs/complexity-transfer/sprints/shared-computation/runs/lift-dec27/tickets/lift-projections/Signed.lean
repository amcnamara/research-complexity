import Projections
import Pullback

/- Exact transfer for the hard domain. The graph datatype is from SYNTH.
The clauses and their simultaneous signed filling are hypotheses. -/
namespace ProjectionGap.Signed
open LiftSynth
noncomputable section

variable {X Y X' Y' O P V I J K : Type} {n : ℕ}

def inverse {R : X → Y → O → Prop} {S : X' → Y' → P → Prop}
    (l : X → X') (r : Y → Y') (g : P → O)
    (all : ∀ x y p, S (l x) (r y) p → R x y (g p))
    (D : Cover S n) : Cover R n where
  root := D.root
  left v x := D.left v (l x)
  right v y := D.right v (r y)
  fullL _ := D.fullL _
  fullR _ := D.fullR _
  step := by
    intro v
    rcases D.step v with ⟨p,h⟩ | ⟨u,w,hu,hw,h⟩
    · exact Or.inl ⟨g p, fun x hx y hy => all x y p (h _ hx _ hy)⟩
    · exact Or.inr ⟨u,w,hu,hw,fun _ hx _ hy => h _ hx _ hy⟩

abbrev Test (K : Type) := Bool ⊕ (K × Bool)

def fill (a : V → Test K) (z : K → Bool) (v : V) : Bool :=
  match a v with
  | .inl b => b
  | .inr (i,neg) => if neg then !z i else z i

def address (a : V → Test K) (x : K → Bit) (v : V) : Bit :=
  match a v with
  | .inl _ => 0
  | .inr (i,_) => x i

def table (a : V → Test K) (b : K → Bit → Bool) (v : V) (j : Bit) : Bool :=
  match a v with
  | .inl z => z
  | .inr (i,neg) => if neg then !b i j else b i j

theorem commute (a : V → Test K) (x : K → Bit) (b : K → Bit → Bool) :
    (fun v => table a b v (address a x v)) = fill a (fun i => b i (x i)) := by
  funext v
  rcases ha : a v with z | ⟨i,neg⟩ <;> simp [address, table, fill, ha]

variable [Fintype J] (f : I × J ↪ V) (C : AddSubgroup (I → Bit))
    (a : V → Test K) (pinned : ∀ i j, ∃ b, a (f (i,j)) = .inl b)

include pinned in
theorem allowed (x : K → Bit) : address a x ∈ rows f C := by
  have eq : par f (address a x) = 0 := by
    funext i
    apply Finset.sum_eq_zero
    intro j _
    obtain ⟨b,hb⟩ := pinned i j
    simp [address,hb]
  change par f _ ∈ C
  rw [eq]
  exact C.zero_mem

def restricted (S : (V → Bool) → P → Prop) (x : rows f C)
    (b : V → Bit → Bool) : P → Prop :=
  S (fun v => b v (x.val v))

def full (R : (K → Bool) → O → Prop) (x : K → Bit) (b : K → Bit → Bool) :
    O → Prop := R (fun i => b i (x i))

include pinned in
theorem cost (R : (K → Bool) → O → Prop) (S : (V → Bool) → P → Prop)
    (g : P → O) (decode : ∀ z p, S (fill a z) p → R z (g p))
    (L : ℕ) (prior : ∀ m, Cover (full R) m → L < m)
    (D : Cover (restricted f C S) n) : L < n := by
  apply prior n
  refine inverse (fun x => ⟨address a x, allowed f C a pinned x⟩) (table a) g ?_ D
  intro x y p h
  change S (fun v => table a y v (address a x v)) p at h
  rw [commute] at h
  exact decode _ _ h

#print axioms commute
#print axioms allowed
#print axioms cost
end
end ProjectionGap.Signed
