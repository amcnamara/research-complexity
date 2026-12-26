import Std.Tactic

/-! A joint membership and routing check for the restart construction.
The variables are listed once when the counts denote Hamming weights.
The source root is an inner node, allowing a trivial wrapper for a leaf root.
A threshold exit below names the separate strict-weight subprotocol.
-/
namespace Restart

open Classical
abbrev Word (I : Type) := I → Prop
variable {I J Q : Type}

def dropOn (y w : Word I) : Word I := fun i => y i ∧ ¬ w i
def forward (x y : Word I) (i : I) : Prop := x i ∧ ¬ y i
noncomputable def wt (xs : List I) (x : Word I) : Nat :=
  (xs.filter (fun i => decide (x i))).length
noncomputable def gone (xs : List I) (y w : Word I) : Nat :=
  wt xs (fun i => y i ∧ w i)

theorem count (xs : List I) (y w : Word I) :
    wt xs (dropOn y w) + gone xs y w = wt xs y := by
  induction xs with
  | nil => simp [wt, gone]
  | cons i xs ih =>
    unfold gone wt dropOn at *
    by_cases h : y i <;> by_cases e : w i <;> simp [h,e] at * <;> omega

theorem strict (xs : List I) (y w v : Word I) (h : ∀ i, y i → w i → v i)
    (i : I) (hi : i ∈ xs) (move : y i ∧ ¬ w i ∧ v i) :
    gone xs y w < gone xs y v := by
  have weak (l : List I) : gone l y w ≤ gone l y v := by
    induction l with
    | nil => simp [gone,wt]
    | cons j l ih =>
      have hh := h j
      unfold gone wt at *
      by_cases a : y j <;> by_cases b : w j <;> by_cases c : v j <;>
        simp [a,b,c] at * <;> omega
  induction xs with
  | nil => simp at hi
  | cons j xs ih =>
    have hh := h j
    have he := weak xs
    simp only [List.mem_cons] at hi
    rcases hi with eq|tail
    · subst j
      unfold gone wt at *
      simp [move] at * <;> omega
    · have ht := ih tail
      unfold gone wt at *
      by_cases a : y j <;> by_cases b : w j <;> by_cases c : v j <;>
        simp [a,b,c] at * <;> omega

/-- Ordinary direction allowed at a leaf, with a specified pool of reverse exits. -/
structure Source (I J : Type) (f : Word I → Prop) (pool : Word I) where
  root : J
  rank : J → Nat
  live : J → Word I → Word I → Prop
  next : J → Word I → Word I → J ⊕ I
  start : ∀ x y, f x → ¬ f y → live root x y
  closed : ∀ j x y, f x → ¬ f y → live j x y →
    match next j x y with
    | .inl k => live k x y ∧ rank k < rank j
    | .inr i => forward x y i ∨ (forward y x i ∧ pool i)

/-- A public mask at each stage. The update keeps actual cleared ones. -/
structure Masks (I Q : Type) (pool : Word I) (allow : Word I → Prop)
    (xs : List I) (r : Nat) where
  first : Q
  stage : Q → Nat
  initial : stage first = 0
  mask : Q → Word I
  empty : ∀ i, ¬ mask first i
  fresh : Q → I → Word I → Word I → Q
  update : ∀ q i x y, allow x → (∀ j, mask q j → ¬ x j) →
    stage q ≤ gone xs y (mask q) → gone xs y (mask q) < r →
    pool i → forward (dropOn y (mask q)) x i →
    (∀ j, mask (fresh q i x y) j → ¬ x j) ∧
    (∀ j, y j → mask q j → mask (fresh q i x y) j) ∧
    mask (fresh q i x y) i ∧ stage q < stage (fresh q i x y) ∧
    stage (fresh q i x y) ≤ gone xs y (mask q) + 1

variable {f : Word I → Prop} {pool : Word I} {allow : Word I → Prop}
  (P : Source I J f pool) {xs : List I} {r : Nat} (D : Masks I Q pool allow xs r)

def ok (x y : Word I) (q : Q) (j : J) : Prop :=
  (∀ i, D.mask q i → ¬ x i) ∧
  D.stage q ≤ gone xs y (D.mask q) ∧
  (gone xs y (D.mask q) < r → P.live j x (dropOn y (D.mask q)))

-- Either another state, a genuine answer, or an exit to weight comparison.
noncomputable def move (x y : Word I) (q : Q) (j : J) : (Q × J) ⊕ (I ⊕ Q) :=
  if r ≤ gone xs y (D.mask q) then .inr (.inr q) else
  match P.next j x (dropOn y (D.mask q)) with
  | .inl k => .inl (q,k)
  | .inr i => if x i then .inr (.inl i) else .inl (D.fresh q i x y, P.root)

def Increasing (f : Word I → Prop) : Prop :=
  ∀ u v, (∀ i, u i → v i) → f u → f v

theorem negative (mono : Increasing f) (y w : Word I) (no : ¬ f y) :
    ¬ f (dropOn y w) := fun h => no (mono _ _ (fun _ hi => hi.1) h)

theorem start (mono : Increasing f) (x y : Word I) (yes : f x) (no : ¬ f y) :
    ok P D x y D.first P.root :=
  ⟨fun i hi => False.elim (D.empty i hi),
    by rw [D.initial]; exact Nat.zero_le _, fun _ => P.start _ _ yes (negative mono _ _ no)⟩

theorem closed (all : ∀ i, i ∈ xs) (mono : Increasing f) (x y : Word I)
    (yes : f x) (no : ¬ f y) (use : allow x) (a : Nat)
    (low : a ≤ wt xs x) (high : wt xs y < a+r)
    (q : Q) (j : J) (valid : ok P D x y q j) :
    match move P D x y q j with
    | .inl (p,k) => ok P D x y p k ∧
        (D.stage q < D.stage p ∨ (p = q ∧ P.rank k < P.rank j))
    | .inr (.inl i) => forward x y i
    | .inr (.inr p) => wt xs (dropOn y (D.mask p)) < wt xs x ∧
        (∀ i, forward x (dropOn y (D.mask p)) i → forward x y i) := by
  obtain ⟨guard, level, live⟩ := valid
  unfold move
  by_cases h : r ≤ gone xs y (D.mask q)
  · rw [if_pos h]
    have hc := count xs y (D.mask q)
    exact ⟨by omega, fun i hf =>
      ⟨hf.1, fun hy => hf.2 ⟨hy, fun hw => guard i hw hf.1⟩⟩⟩
  · rw [if_neg h]
    have active : gone xs y (D.mask q) < r := by omega
    have step := P.closed j x _ yes (negative mono _ _ no) (live active)
    cases he : P.next j x (dropOn y (D.mask q)) with
    | inl k =>
      rw [he] at step
      exact ⟨⟨guard, level, fun _ => step.1⟩, Or.inr ⟨rfl,step.2⟩⟩
    | inr i =>
      rw [he] at step
      rcases step with good|back
      · simp only [if_pos good.1]
        exact ⟨good.1, fun hy => good.2 ⟨hy, fun hw => guard i hw good.1⟩⟩
      · obtain ⟨rev, mem⟩ := back
        simp only [if_neg rev.2]
        obtain ⟨safe, kept, add, inc, le⟩ :=
          D.update q i x y use guard level active mem rev
        have grow := strict xs y _ _ kept i (all i) ⟨rev.1.1,rev.1.2,add⟩
        exact ⟨⟨safe, by omega, fun _ => P.start _ _ yes (negative mono _ _ no)⟩,
          Or.inl inc⟩

#print axioms start
#print axioms closed
end Restart
