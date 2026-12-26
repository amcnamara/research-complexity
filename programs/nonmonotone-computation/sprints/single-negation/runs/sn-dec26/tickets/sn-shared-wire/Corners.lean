import Std

/-! Semantic proof of the correction using covered squares in (13) and (18).
    Predicates represent bits. The direction b may depend on the original x.
    Degenerate squares satisfy the first alternative. -/
namespace Corners

variable {I X : Type}

-- A joint move is possible when every square over the relevant steps closes.
theorem combine (l : List I) (w : X → Prop) (step : I → X → X)
    (done : I → X → Prop) (want : I → Prop)
    (hit : ∀ i x, done i (step i x))
    (save : ∀ i j x, done i x → done i (step j x))
    (square : ∀ x i j, want i → want j → w x → w (step i x) →
      w (step j x) → w (step j (step i x)))
    (x : X) (hx : w x) (single : ∀ i, want i → w (step i x)) :
    ∃ y, w y ∧ (∀ i, done i x → done i y) ∧ (∀ i ∈ l, want i → done i y) := by
  classical
  induction l generalizing x with
  | nil => exact ⟨x, hx, fun _ h => h, by simp⟩
  | cons i l ih =>
    by_cases hi : want i
    · obtain ⟨y, hy, keep, rest⟩ :=
        ih (step i x) (single i hi) fun j hj =>
          square x i j hi hj hx (single i hi) (single j hj)
      refine ⟨y, hy, fun j hj => keep j (save j i x hj), ?_⟩
      intro j mem hj
      rcases List.mem_cons.mp mem with e | h
      · subst j; exact keep i (hit i x)
      · exact rest j h hj
    · obtain ⟨y, hy, keep, rest⟩ := ih x hx single
      refine ⟨y, hy, keep, ?_⟩
      intro j mem hj
      rcases List.mem_cons.mp mem with e | h
      · subst j; exact (hi hj).elim
      · exact rest j h hj

abbrev Word (I : Type) := I → Prop
abbrev Bit (I : Type) := Word I → Prop
def le (x y : Word I) := ∀ i, x i → y i
def mono (a : Bit I) : Prop := ∀ ⦃x y⦄, le x y → a x → a y
def up (i : I) (x : Word I) : Word I := fun j => x j ∨ j = i
def down (i : I) (x : Word I) : Word I := fun j => x j ∧ j ≠ i
def union (x y : Word I) : Word I := fun i => x i ∨ y i
def inter (x y : Word I) : Word I := fun i => x i ∧ y i

structure Source (I : Type) where
  a : Bit I
  d : Bit I
  g : Bit I
  ma : mono a
  md : mono d
  mg : mono g
  mf : mono (fun x => a x ∨ (d x ∧ ¬g x))

variable (s : Source I) (b : Word I → Word I) (lo hi : Bit I)
def pivotal (x : Word I) := ¬s.a x ∧ s.d x
def image (x : Word I) : Word I :=
  fun i => (b x i ∧ ¬ s.a (up i x)) ∨ (¬b x i ∧ ¬ s.d (down i x))

-- The mask lists are represented by their sets of words.
def upperCovered :=
  ∀ x y i j, pivotal s x → le x y → le y (union x (b x)) →
    b x i → b x j → pivotal s y → ¬s.g y →
    pivotal s (up i y) → pivotal s (up j y) →
      pivotal s (up j (up i y)) ∨ ∃ z, lo z ∧ le y z

def lowerCovered :=
  ∀ x y i j, pivotal s x → le y x → le (inter x (b x)) y →
    ¬b x i → ¬b x j → pivotal s y → s.g y →
    pivotal s (down i y) → pivotal s (down j y) →
      pivotal s (down j (down i y)) ∨ ∃ z, hi z ∧ le z y

def wire (x : Word I) :=
  (¬s.g (image s b x) ∨ ∃ z, lo z ∧ s.d (inter x z)) ∧
  (∀ z, hi z → s.a (union x z))

theorem lowSide (l : List I) (all : ∀ i, i ∈ l) (cov : upperCovered s b lo)
    (x : Word I) (wx : pivotal s x) (gx : ¬s.g x) :
    ¬s.g (image s b x) ∨ ∃ z, lo z ∧ s.d (inter x z) := by
  classical
  by_cases cover : ∃ z, lo z ∧ le x z
  · obtain ⟨z, hz, xz⟩ := cover
    exact Or.inr ⟨z, hz, s.md (fun i h => ⟨h, xz i h⟩) wx.2⟩
  let w := fun y => pivotal s y ∧ le x y ∧ le y (union x (b x))
  let want := fun i => b x i ∧ ¬s.a (up i x)
  have low (y) (wy : w y) : ¬ s.g y := by
    rcases s.mf wy.2.1 (Or.inr ⟨wx.2, gx⟩) with h | h
    · exact (wy.1.1 h).elim
    · exact h.2
  have sq : ∀ y i j, want i → want j → w y → w (up i y) →
      w (up j y) → w (up j (up i y)) := by
    intro y i j wi wj wy yi yj
    rcases cov x y i j wx wy.2.1 wy.2.2 wi.1 wj.1 wy.1 (low y wy) yi.1 yj.1 with h | ⟨z, hz, yz⟩
    · exact ⟨h, fun k hk => Or.inl (yi.2.1 k hk), fun k hk =>
        hk.elim (yi.2.2 k) (fun e => Or.inr (e.symm ▸ wj.1))⟩
    · exact (cover ⟨z, hz, fun k hk => yz k (wy.2.1 k hk)⟩).elim
  have one : ∀ i, want i → w (up i x) :=
    fun _ h => ⟨⟨h.2, s.md (fun _ a => Or.inl a) wx.2⟩, fun _ a => Or.inl a,
      fun _ a => a.elim Or.inl (fun e => Or.inr (e.symm ▸ h.1))⟩
  obtain ⟨y, wy, _, bits⟩ := combine l w up (fun i u => u i) want
    (fun _ _ => Or.inr rfl) (fun _ _ _ h => Or.inl h) sq x ⟨wx, fun _ h => h, fun _ h => Or.inl h⟩ one
  have ry : le (image s b x) y := by
    intro i ri
    rcases ri with h | ⟨_, kill⟩
    · exact bits i (all i) h
    · apply wy.2.1
      exact Classical.byContradiction fun off =>
        kill (s.md (fun _ a => ⟨a, fun e => off (e ▸ a)⟩) wx.2)
  exact Or.inl fun yes => low y wy (s.mg ry yes)

theorem highSide (l : List I) (all : ∀ i, i ∈ l) (cov : lowerCovered s b hi)
    (x : Word I) (wx : pivotal s x) (gx : s.g x) :
    s.g (image s b x) ∨ ∃ z, hi z ∧ ¬s.a (union x z) := by
  classical
  by_cases cover : ∃ z, hi z ∧ le z x
  · obtain ⟨z, hz, zx⟩ := cover
    exact Or.inr ⟨z, hz, fun h => wx.1 (s.ma (fun i a => a.elim id (zx i)) h)⟩
  let w := fun y => pivotal s y ∧ le y x ∧ le (inter x (b x)) y
  let want := fun i => ¬b x i ∧ s.d (down i x)
  have high (y) (wy : w y) : s.g y := by
    apply Classical.byContradiction
    intro off
    rcases s.mf wy.2.1 (Or.inr ⟨wy.1.2, off⟩) with h | h
    · exact wx.1 h
    · exact h.2 gx
  have sq : ∀ y i j, want i → want j → w y → w (down i y) →
      w (down j y) → w (down j (down i y)) := by
    intro y i j wi wj wy yi yj
    rcases cov x y i j wx wy.2.1 wy.2.2 wi.1 wj.1 wy.1 (high y wy) yi.1 yj.1 with h | ⟨z, hz, zy⟩
    · exact ⟨h, fun k hk => yi.2.1 k hk.1, fun k hk =>
        ⟨yi.2.2 k hk, fun e => wj.1 (e ▸ hk.2)⟩⟩
    · exact (cover ⟨z, hz, fun k hk => wy.2.1 k (zy k hk)⟩).elim
  have one : ∀ i, want i → w (down i x) :=
    fun _ h => ⟨⟨fun a => wx.1 (s.ma (fun _ t => t.1) a), h.2⟩, fun _ a => a.1,
      fun _ a => ⟨a.1, fun e => h.1 (e ▸ a.2)⟩⟩
  obtain ⟨y, wy, _, bits⟩ := combine l w down (fun i u => ¬u i) want
    (fun _ _ h => h.2 rfl) (fun _ _ _ h e => h e.1) sq x ⟨wx, fun _ h => h, fun _ h => h.1⟩ one
  have yr : le y (image s b x) := by
    intro i yi
    by_cases bi : b x i
    · exact Or.inl ⟨bi, fun h => wx.1 (s.ma (fun j a =>
        a.elim id (fun e => e.symm ▸ wy.2.1 i yi)) h)⟩
    · exact Or.inr ⟨bi, fun kept => bits i (all i) ⟨bi, kept⟩ yi⟩
  exact Or.inl (s.mg yr (high y wy))

theorem repair (l : List I) (all : ∀ i, i ∈ l)
    (lowMask : ∀ z, lo z → ¬s.g z) (highMask : ∀ z, hi z → s.g z)
    (uc : upperCovered s b lo) (lc : lowerCovered s b hi)
    (x : Word I) (wx : pivotal s x) : wire s b lo hi x ↔ ¬s.g x := by
  constructor
  · intro h on
    rcases highSide s b hi l all lc x wx on with r | ⟨z, hz, stop⟩
    · rcases h.1 with no | ⟨z, hz, ok⟩
      · exact no r
      have off : ¬s.g (inter x z) := fun yes => lowMask z hz (s.mg (fun _ a => a.2) yes)
      rcases s.mf (fun _ a => a.1) (Or.inr ⟨ok, off⟩) with pass | pass
      · exact wx.1 pass
      · exact pass.2 on
    · exact stop (h.2 z hz)
  · intro off
    refine ⟨lowSide s b lo l all uc x wx off, ?_⟩
    intro z hz
    have on : s.g (union x z) := s.mg (fun _ a => Or.inr a) (highMask z hz)
    rcases s.mf (fun _ a => Or.inl a) (Or.inr ⟨wx.2, off⟩) with pass | pass
    · exact pass
    · exact (pass.2 on).elim

#print axioms combine
#print axioms lowSide
#print axioms highSide
#print axioms repair

end Corners
