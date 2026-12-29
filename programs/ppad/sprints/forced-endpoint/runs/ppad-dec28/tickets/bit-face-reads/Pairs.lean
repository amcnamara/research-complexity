import Std

/- A local proposal with one flag per condition. The separate high field
   (data, guard and spare bits) is copied by both maps. -/
namespace FacePairs

variable {I : Type} {X : Type}

structure Vertex (X I : Type) where
  high : X
  flags : I → Bool
  low : Bool

def update (ok old : Bool) := if ok then false else !old

def S (tests : X → Bool → I → Bool) (x : Vertex X I) : Vertex X I :=
  ⟨x.high, fun i => update (tests x.high x.low i) (x.flags i), !x.low⟩

def P (pick : X → Bool) (x : Vertex X I) : Vertex X I :=
  ⟨x.high, x.flags, if x.low then false else pick x.high⟩

theorem update_fixed (ok z : Bool) :
    update ok z = z ↔ ok = true ∧ z = false := by
  cases ok <;> cases z <;> decide

/-- The extra hypothesis is needed only for a reverse edge. -/
theorem outgoing (tests : X → Bool → I → Bool) (pick : X → Bool)
    (reverse : ∀ h, (∀ i, tests h true i = true) → pick h = true)
    (x : Vertex X I) :
    P pick (S tests x) = x ↔
      (∀ i, tests x.high x.low i = true) ∧ (∀ i, x.flags i = false) := by
  constructor
  · intro eq
    have each : ∀ i, tests x.high x.low i = true ∧ x.flags i = false :=
      fun i => (update_fixed _ _).mp (congrArg (fun z => z.flags i) eq)
    exact ⟨fun i => (each i).1, fun i => (each i).2⟩
  · rintro ⟨ht, hf⟩
    have flags :
        (fun i => update (tests x.high x.low i) (x.flags i)) = x.flags := by
      exact funext fun i => (update_fixed _ _).mpr ⟨ht i, hf i⟩
    have bit : (if !x.low then false else pick x.high) = x.low := by
      cases e : x.low
      · rfl
      · rw [e] at ht
        exact reverse _ ht
    unfold P S
    change Vertex.mk x.high _ (if !x.low then false else pick x.high) = x
    rw [bit]
    exact congrArg (fun v => Vertex.mk x.high v x.low) flags

/-- The test lists on each shore are nonempty. -/
theorem batch {A B : Type} [Nonempty A] [Nonempty B] (l : A → Prop) (r : B → Prop) :
    ((∀ i j, l i ∨ r j) ↔ (∀ i, l i) ∨ (∀ j, r j)) ∧
    ((∀ i j, l i ∧ r j) ↔ (∀ i, l i) ∧ (∀ j, r j)) := by
  obtain ⟨a⟩ := ‹Nonempty A›
  obtain ⟨b⟩ := ‹Nonempty B›
  constructor
  · constructor
    · intro h
      by_cases k : ∀ i, l i
      · exact Or.inl k
      · exact Or.inr fun j => Classical.byContradiction fun hj =>
          k fun i => (h i j).resolve_right hj
    · intro h i j
      exact h.imp (fun hl => hl i) (fun hr => hr j)
  · exact ⟨fun h => ⟨fun i => (h i b).1, fun j => (h a j).2⟩,
           fun h i j => ⟨h.1 i, h.2 j⟩⟩

section Mixture
variable {L B : Type}

def onSet (keep : L → Prop) (x y : L → Bool) : Prop :=
  ∀ i, keep i → x i = y i

def supported (test : (B → L → Bool) → Bool) (keep : L → Prop) : Prop :=
  ∀ u v, (∀ b, onSet keep (u b) (v b)) → test u = test v

/-- One batch, one product and one active equality. Pinned coordinates
    are already substituted. 'member' selects diagonal assignments in
    the product. 'batchOK' is its closure consequence for this pair
    of tests. 'stripe' can be shared by all live batches. -/
theorem missing_after_freeze
    (own opp : (B → L → Bool) → Bool) (used frozen : L → Prop)
    (a : supported own used) (b : supported opp frozen)
    (member : (L → Bool) → Prop)
    (batchOK : ∀ z, (∀ t, member (z t)) → own z = true ∨ opp z = true)
    (bad : B → L → Bool) (active : own bad = false)
    (stripe : L → Bool) (opposite : opp (fun _ => stripe) = false) :
    ∃ t, ∀ x, member x → onSet frozen x stripe → ¬ onSet used x (bad t) := by
  classical
  apply Classical.byContradiction
  intro no
  have pick : ∀ t, ∃ x, member x ∧ onSet frozen x stripe ∧ onSet used x (bad t) := by
    intro t
    apply Classical.byContradiction
    intro absent
    exact no ⟨t, fun x h hx ex => absent ⟨x, h, hx, ex⟩⟩
  let z t := Classical.choose (pick t)
  have spec (t) := Classical.choose_spec (pick t)
  have left : own z = false := (a z bad fun t => (spec t).2.2).trans active
  have right : opp z = false :=
    (b z (fun _ => stripe) fun t => (spec t).2.1).trans opposite
  have either := batchOK z (fun t => (spec t).1)
  simp [left, right] at either

end Mixture

#print axioms missing_after_freeze
#print axioms outgoing
#print axioms batch
end FacePairs
