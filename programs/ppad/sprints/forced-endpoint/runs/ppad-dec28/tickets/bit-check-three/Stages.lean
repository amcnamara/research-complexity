import Std

/- Quantifiers for the single-oracle assertion. cut is exclusive.
   A stage may look ahead arbitrarily far, but fixes a finite prefix
   that defeats its machine pair under every later extension. -/
namespace OracleStages

abbrev Oracle := List Bool → Bool

structure Prefix where
  cut : Nat
  answer : Oracle

def agrees (p : Prefix) (Y : Oracle) :=
  ∀ x : List Bool, x.length < p.cut → Y x = p.answer x

def step (bad : Nat → Oracle → Prop) (i : Nat) (p q : Prefix) :=
  p.cut < q.cut ∧ agrees p q.answer ∧ ∀ Y, agrees q Y → bad i Y

variable (bad : Nat → Oracle → Prop) (advance : ∀ i p, ∃ q, step bad i p q)

noncomputable def seq : Nat → Prefix
  | 0 => ⟨0,fun _ => false⟩
  | i+1 => Classical.choose (advance i (seq i))

theorem nextStep (i : Nat) :
    step bad i (seq bad advance i) (seq bad advance (i+1)) := by
  rw [seq]
  exact Classical.choose_spec (advance i _)

include advance in
theorem singleOracle : ∃ Y, ∀ i, bad i Y := by
  let p := seq bad advance
  have h (i : Nat) : step bad i (p i) (p (i+1)) := nextStep bad advance i
  have grows (i : Nat) : i ≤ (p i).cut := by
    induction i with
    | zero => exact Nat.zero_le _
    | succ i ih => exact Nat.lt_of_le_of_lt ih (h i).1
  have preserved (i j : Nat) (ij : i ≤ j) :
      (p i).cut ≤ (p j).cut ∧ agrees (p i) (p j).answer := by
    obtain ⟨d,rfl⟩ := Nat.le.dest ij
    clear ij
    induction d with
    | zero => exact ⟨Nat.le_refl _,fun _ _ => rfl⟩
    | succ d ih =>
      have e := h (i+d)
      refine ⟨Nat.le_trans ih.1 (Nat.le_of_lt e.1), ?_⟩
      intro x hx
      exact (e.2.1 x (Nat.lt_of_lt_of_le hx ih.1)).trans (ih.2 x hx)
  let Y : Oracle := fun x => (p (x.length+1)).answer x
  have all (i : Nat) : agrees (p i) Y := by
    intro x hx
    by_cases e : i ≤ x.length+1
    · exact (preserved _ _ e).2 x hx
    · have long := grows (x.length+1)
      exact ((preserved (x.length+1) i (by omega)).2 x (by omega)).symm
  exact ⟨Y,fun i => (h i).2.2 Y (all (i+1))⟩

#print axioms nextStep
#print axioms singleOracle

-- One bit for a width-k vertex, direction and output index.
def address (k : Nat) (v : List Bool) (b : Bool) (i : List Bool) :=
  List.replicate k true ++ (false :: (v ++ (b :: i)))

theorem width (k : Nat) (v i : List Bool) (b : Bool)
    (hv : v.length = k) (hi : i.length = k) :
    (address k v b i).length = 3*k+2 := by
  simp [address,hv,hi]
  omega

theorem inject (k : Nat) {u v i j : List Bool} {b c : Bool}
    (hu : u.length = k) (hv : v.length = k)
    (eq : address k u b i = address k v c j) : u = v ∧ b = c ∧ i = j := by
  have he := (List.cons.inj (List.append_cancel_left eq)).2
  obtain ⟨h,h'⟩ := List.append_inj he (hu.trans hv.symm)
  exact ⟨h,List.cons.inj h'⟩

-- Use the old prefix, one fresh length, and zeros elsewhere.
def fill (p : Prefix) (k : Nat) (block : Oracle) : Oracle := fun x =>
  if x.length < p.cut then p.answer x
  else if x.length = 3*k+2 then block x else false

theorem fresh (p : Prefix) (k : Nat) (block : Oracle) (hk : p.cut ≤ k)
    (v i : List Bool) (b : Bool) (hv : v.length = k) (hi : i.length = k) :
    fill p k block (address k v b i) = block (address k v b i) := by
  have e := width k v i b hv hi
  have h : ¬ (address k v b i).length < p.cut := by omega
  simp [fill,h,e,show ¬ 3*k+2 < p.cut by omega]

-- ok i k Y represents success of the clocked pair i on the fixed
-- encoded source at width k with oracle Y. A single failure may depend
-- on all vertices of the computed target, not just one given label.
theorem diagonal (ok : Nat → Nat → Oracle → Prop)
    (finiteView : ∀ i k Y, ∃ r : Nat, ∀ Z, agrees ⟨r,Y⟩ Z → (ok i k Y ↔ ok i k Z))
    (obstruction : ∀ i p, ∃ k block, p.cut ≤ k ∧ ¬ok i k (fill p k block)) :
    ∃ Y, ∀ i, ∃ k, ¬ok i k Y := by
  apply singleOracle (fun i Y => ∃ k, ¬ok i k Y)
  intro i p
  obtain ⟨k,b,hk,fail⟩ := obstruction i p
  obtain ⟨r,locality⟩ := finiteView i k (fill p k b)
  let q : Prefix := ⟨max r (3*k+3),fill p k b⟩
  refine ⟨q,?_,?_,?_⟩
  · change p.cut < max r (3*k+3)
    omega
  · intro x hx
    exact if_pos hx
  · intro Z hZ
    have stable : agrees ⟨r, fill p k b⟩ Z := fun x hx =>
      hZ x (Nat.lt_of_lt_of_le hx (Nat.le_max_left r (3*k+3)))
    exact ⟨k,fun yes => fail ((locality Z stable).mpr yes)⟩

#print axioms width
#print axioms inject
#print axioms fresh
#print axioms diagonal

end OracleStages
