import Std

/- A bipartite graph has a copy of α on each shore. The two graphs use
   the same nonempty finite sheet set over every vertex. The lift of a
   retained edge is a permutation between its two fibers. -/
namespace MatchingCover

variable {α σ : Type}

def Inj {A B : Type} (f : A → B) := ∀ ⦃a b⦄, f a = f b → a = b

/-- A matching saturating the left shore. On finite equal shores it is perfect. -/
def Matches (G : α → α → Prop) :=
  ∃ f : α → α, Inj f ∧ ∀ x, G x (f x)

/-- Every list covering the neighborhood of a set is at least as long as the set. -/
def Hall (G : α → α → Prop) :=
  ∀ X Y : List α, X.Nodup → (∀ x ∈ X, ∀ y, G x y → y ∈ Y) → X.length ≤ Y.length

def Lift (G : α → α → Prop) (p : α → α → σ → σ) (u v : α × σ) :=
  G u.1 v.1 ∧ p u.1 v.1 u.2 = v.2

theorem ascend {G : α → α → Prop} {p : α → α → σ → σ}
    (hp : ∀ x y, G x y → Inj (p x y)) (h : Matches G) : Matches (Lift G p) := by
  obtain ⟨f, hf, edge⟩ := h
  refine ⟨fun x => (f x.1, p x.1 (f x.1) x.2), ?_, fun x => ⟨edge x.1, rfl⟩⟩
  rintro ⟨a,i⟩ ⟨b,j⟩ eq
  obtain ⟨h1,h2⟩ := Prod.mk.inj eq
  have e : a = b := hf h1
  subst b
  exact Prod.ext rfl (hp a (f a) (edge a) h2)

private def fibers (xs : List α) (s : List σ) :=
  xs.flatMap (fun x => s.map (Prod.mk x))

private theorem mem_fibers (u : α × σ) (xs : List α) (s : List σ) :
    u ∈ fibers xs s ↔ u.1 ∈ xs ∧ u.2 ∈ s := by
  rcases u with ⟨x,i⟩
  simp [fibers, List.mem_flatMap, List.mem_map]

private theorem len_fibers (xs : List α) (s : List σ) :
    (fibers xs s).length = xs.length * s.length := by
  induction xs with
  | nil => simp [fibers]
  | cons x xs ih =>
    change (s.map (Prod.mk x) ++ fibers xs s).length = _
    simp [ih, Nat.succ_mul, Nat.add_comm]

private theorem distinct_fibers {xs : List α} {s : List σ} (hx : xs.Nodup) (hs : s.Nodup) :
    (fibers xs s).Nodup := by
  induction xs with
  | nil => simp [fibers]
  | cons x xs ih =>
    obtain ⟨absent,tail⟩ := List.nodup_cons.mp hx
    change (s.map (Prod.mk x) ++ fibers xs s).Nodup
    refine List.pairwise_append.mpr ⟨List.pairwise_map.mpr ?_, ih tail, ?_⟩
    · exact List.Pairwise.imp (fun ne e => ne (Prod.mk.inj e).2) hs
    · intro a ha b hb e
      obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
      subst b
      exact absent ((mem_fibers _ _ _).mp hb).1

private theorem count_injection {A B : Type} (f : A → B) (hf : Inj f)
    {xs : List A} {ys : List B} (hx : xs.Nodup)
    (inside : ∀ x ∈ xs, f x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    obtain ⟨absent,tail⟩ := List.nodup_cons.mp hx
    have hy := inside x (by simp)
    have sub : ∀ y ∈ xs, f y ∈ ys.erase (f x) := by
      intro y h
      have ne : f y ≠ f x := fun e => absent ((hf e) ▸ h)
      exact (List.mem_erase_of_ne ne).mpr (inside y (by simp [h]))
    have H := ih tail sub
    rw [List.length_erase_of_mem hy] at H
    have := List.length_pos_of_mem hy
    simp only [List.length_cons]
    omega

theorem descend_hall {G : α → α → Prop} {p : α → α → σ → σ}
    (s : List σ) (hs : s.Nodup) (all : ∀ i, i ∈ s) (pos : 0 < s.length)
    (h : Matches (Lift G p)) : Hall G := by
  obtain ⟨f, hf, edge⟩ := h
  intro X Y hx hy
  have bound : (fibers X s).length ≤ (fibers Y s).length := by
    apply count_injection f hf (distinct_fibers hx hs)
    intro u hu
    exact (mem_fibers _ _ _).mpr
      ⟨hy u.1 ((mem_fibers _ _ _).mp hu).1 (f u).1 (edge u).1, all _⟩
  rw [len_fibers, len_fibers] at bound
  exact Nat.le_of_mul_le_mul_right bound pos

/-- Hall sufficiency for the base graph is the only matching theorem assumed. -/
theorem matches_iff {G : α → α → Prop} {p : α → α → σ → σ}
    (s : List σ) (hs : s.Nodup) (all : ∀ i, i ∈ s) (pos : 0 < s.length)
    (hp : ∀ x y, G x y → Inj (p x y)) (hall : Hall G → Matches G) :
    Matches (Lift G p) ↔ Matches G :=
  ⟨fun h => hall (descend_hall s hs all pos h), ascend hp⟩

#print axioms ascend
#print axioms descend_hall
#print axioms matches_iff
end MatchingCover
