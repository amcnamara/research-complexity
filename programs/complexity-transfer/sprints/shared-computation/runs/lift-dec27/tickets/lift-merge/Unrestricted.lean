import Line

/-! Allow redundant covers, repeated children and unused nodes. Minimize the
reachable set using the same rectangles, ranks and sink labels. -/

namespace MergeCharge
open scoped Classical
noncomputable section

variable {J T X Y : Type}

structure Frame (J T X Y : Type) where
  rk : J ⊕ T → ℕ
  mem : J ⊕ T → X → Y → Prop
  cross : ∀ v x y a b, mem v x y → mem v a b → mem v x b

structure Routing (F : Frame J T X Y) where
  root : J ⊕ T
  child : J → Bool → J ⊕ T
  down : ∀ j k, F.rk (child j k) < F.rk (.inl j)
  full : ∀ x y, F.mem root x y
  cover : ∀ j x y, F.mem (.inl j) x y → ∃ k, F.mem (child j k) x y

namespace Routing

variable {F : Frame J T X Y} (R : Routing F)

inductive Live : J ⊕ T → Prop where
  | start : Live R.root
  | step (j : J) (k : Bool) : Live (.inl j) → Live (R.child j k)

def Proper := ∀ j, R.Live (.inl j) → ∀ k,
  ∃ x y, F.mem (.inl j) x y ∧ ¬ F.mem (R.child j k) x y

def skip (j : J) (k : Bool) (v : J ⊕ T) :=
  if v = .inl j then R.child j k else v

theorem rank_skip (j : J) (k : Bool) (v : J ⊕ T) : F.rk (R.skip j k v) ≤ F.rk v := by
  by_cases h : v = Sum.inl j
  · simpa [skip,h] using (R.down j k).le
  · simp [skip,h]

theorem live_skip (j : J) (k : Bool) {v : J ⊕ T} (l : R.Live v) :
    R.Live (R.skip j k v) ∧ R.skip j k v ≠ Sum.inl j := by
  by_cases h : v = Sum.inl j
  · subst v
    have ne : R.child j k ≠ Sum.inl j := fun eq => by
      have a := R.down j k
      rw [eq] at a
      exact Nat.lt_irrefl _ a
    simp only [skip,if_true]
    exact ⟨.step j k l,ne⟩
  · simpa [skip,h] using l

variable {j : J} {k : Bool}

def Redundant (j : J) (k : Bool) := ∀ x y, F.mem (.inl j) x y → F.mem (R.child j k) x y

theorem keep (h : R.Redundant j k) (v : J ⊕ T) (x : X) (y : Y)
    (m : F.mem v x y) : F.mem (R.skip j k v) x y := by
  unfold skip
  split
  · subst v; exact h _ _ m
  · exact m

def bypass (h : R.Redundant j k) : Routing F where
  root := R.skip j k R.root
  child := fun i b => R.skip j k (R.child i b)
  down := fun i b => Nat.lt_of_le_of_lt (R.rank_skip j k _) (R.down i b)
  full := fun x y => R.keep h _ _ _ (R.full x y)
  cover := by
    intro i x y m
    obtain ⟨b,hb⟩ := R.cover i x y m
    exact ⟨b,R.keep h _ _ _ hb⟩

theorem fewer (h : R.Redundant j k) {v : J ⊕ T} (l : (R.bypass h).Live v) :
    R.Live v ∧ v ≠ Sum.inl j := by
  induction l with
  | start => exact R.live_skip j k .start
  | step i b _ ih => exact R.live_skip j k (.step i b ih.1)

abbrev Inner := {j : J // R.Live (.inl j)}
abbrev Sink := {t : T // R.Live (.inr t)}

def incl : R.Inner ⊕ R.Sink → J ⊕ T := Sum.map Subtype.val Subtype.val

theorem inj : Function.Injective R.incl :=
  Sum.map_injective.mpr ⟨Subtype.val_injective,Subtype.val_injective⟩

def pack (v : J ⊕ T) (h : R.Live v) : R.Inner ⊕ R.Sink :=
  match v with
  | .inl a => .inl ⟨a,h⟩
  | .inr t => .inr ⟨t,h⟩

theorem incl_pack (v : J ⊕ T) (h : R.Live v) : R.incl (R.pack v h) = v := by
  cases v <;> rfl

theorem incl_live (v : R.Inner ⊕ R.Sink) : R.Live (R.incl v) := by
  cases v with
  | inl j => exact j.property
  | inr t => exact t.property

theorem from_parent {v : J ⊕ T} (l : R.Live v) :
    v = R.root ∨ ∃ i b, R.Live (.inl i) ∧ R.child i b = v := by
  cases l with
  | start => exact Or.inl rfl
  | step i b hi => exact Or.inr ⟨i,b,hi,rfl⟩

def reduced (ok : R.Proper) (a : J) (eq : R.root = .inl a) :
    Cover R.Inner R.Sink X Y where
  root := ⟨a,eq ▸ Live.start⟩
  child := fun i b => R.pack (R.child i.val b) (.step _ b i.property)
  rk := fun v => F.rk (R.incl v)
  down := by
    intro i b
    rw [incl_pack]
    exact R.down _ _
  incoming := by
    intro v
    rcases R.from_parent (R.incl_live v) with h | ⟨i,b,hi,h⟩
    · exact Or.inl (R.inj (h.trans eq))
    · refine Or.inr ⟨⟨i,hi⟩,b,R.inj ?_⟩
      rw [incl_pack]; exact h
  mem := fun v => F.mem (R.incl v)
  full := fun x y => show F.mem (.inl a) x y from eq ▸ R.full x y
  cross := fun _ => F.cross _
  cover := by
    intro i x y h
    obtain ⟨b,hb⟩ := R.cover i.val _ _ h
    exact ⟨b,by rw [incl_pack]; exact hb⟩
  proper := by
    intro i b
    simp only [incl_pack]
    exact ok _ i.property _

variable [Fintype J] [Fintype T]

def used := Finset.univ.filter R.Live

theorem normalize (start : Routing F) : ∃ A : Routing F, A.Proper := by
  have ex : ∃ m, ∃ A : Routing F, A.used.card = m := ⟨_,start,rfl⟩
  obtain ⟨A,hA⟩ := Nat.find_spec ex
  refine ⟨A,?_⟩
  intro i live b
  by_contra bad
  have h : A.Redundant i b := by
    intro x y h
    by_contra miss
    exact bad ⟨x,y,h,miss⟩
  have sub : (A.bypass h).used ⊆ A.used := by
    intro v hv
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(A.fewer h (Finset.mem_filter.mp hv).2).1⟩
  have ss : (A.bypass h).used ⊂ A.used := by
    apply (Finset.ssubset_iff_of_subset sub).mpr
    exact ⟨.inl i,Finset.mem_filter.mpr ⟨Finset.mem_univ _, live⟩,
      fun hi => (A.fewer h (Finset.mem_filter.mp hi).2).2 rfl⟩
  have small := Nat.find_min' ex (m := (A.bypass h).used.card) ⟨_,rfl⟩
  have lt := Finset.card_lt_card ss
  omega

end Routing

namespace Line
variable {n : ℕ} {M : Type}
  {F : Frame J T (Row n M) (Table n M)} {label : T → ℕ}

def Valid (F : Frame J T (Row n M) (Table n M)) (label : T → ℕ) :=
  ∀ t a b, F.mem (.inr t) a b → fall a b (label t)

theorem root_internal [Nontrivial M] (ok : Valid F label) (A : Routing F) :
    ∃ j, A.root = Sum.inl j := by
  cases e : A.root with
  | inl j => exact ⟨j,rfl⟩
  | inr t =>
    let x := Classical.arbitrary M
    have h : ∀ f : Edge n M, label t = pos f := by
      intro f
      exact only (make f x 0) (ok t _ _ (e ▸ A.full _ _))
    have bad := (h (.inl x)).symm.trans (h (.inr (.inl x)))
    simp [pos] at bad

variable [Fintype J] [Fintype T] [Fintype M] [Nontrivial M]

/-- The bound includes arbitrary redundant internal rectangles. No promise on
ownership of an edge pattern, route decisions or incoming degrees. -/
theorem unrestricted (A : Routing F) (ok : Valid F label) :
    let N := n*(Fintype.card M*Fintype.card M)
    let L := 2*Fintype.card M + N
    L ≤ Fintype.card T ∧
    N + 3*L ≤ 2*Fintype.card J + Fintype.card T + 2 ∧
    4*L + N ≤ 2*(Fintype.card (J ⊕ T) + 1) := by
  obtain ⟨R,pr⟩ := Routing.normalize A
  obtain ⟨j,hj⟩ := root_internal ok R
  have good : Solves (R.reduced pr j hj) (fun t => label t.val) :=
    fun t a b h => ok t.val a b h
  have lo := lower good
  have lj : Fintype.card R.Inner ≤ Fintype.card J :=
    Fintype.card_subtype_le _
  have lt : Fintype.card R.Sink ≤ Fintype.card T :=
    Fintype.card_subtype_le _
  dsimp only at lo ⊢
  rw [Fintype.card_sum] at lo ⊢
  omega

theorem unrestricted_binary (A : Routing F) (ok : Valid F label)
    (two : Fintype.card M = 2) :
    10*(n+1) ≤ Fintype.card (J ⊕ T) + 3 ∧
    (10*(n+1) = Fintype.card (J ⊕ T) + 3 → Fintype.card T = 4*(n+1)) := by
  have h := unrestricted A ok
  dsimp only at h
  rw [two,Fintype.card_sum] at h
  rw [Fintype.card_sum]
  omega

#print axioms MergeCharge.Line.unrestricted
#print axioms MergeCharge.Line.unrestricted_binary
end Line

end
end MergeCharge
