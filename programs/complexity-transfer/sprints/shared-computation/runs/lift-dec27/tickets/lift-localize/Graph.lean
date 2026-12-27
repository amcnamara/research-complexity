import Step

/-! One deletion per physical vertex on each side. Vertex indices are
in reverse topological order. Parents may reuse either child freely. -/

namespace Localize
open Finset

variable {I M O : Type} {t D : ℕ} {S : Word I → O → Prop}

def Cylinder (t : ℕ) (C : Finset (Table I M)) :=
  ∃ (J : Finset I) (x : Row I M) (a : Word I), J.card < t ∧
    ∀ y, y ∈ C ↔ Agree J (read x y) a

structure Graph (M : Type) (S : Word I → O → Prop) (D : ℕ) where
  rows : Fin D → Finset (Row I M)
  cols : Fin D → Finset (Table I M)
  root : Fin D
  fullRows : ∀ x, x ∈ rows root
  fullCols : ∀ y, y ∈ cols root
  edges : ∀ v, (∃ o, ∀ x ∈ rows v, ∀ y ∈ cols v, S (read x y) o) ∨
    ∃ u w, u < v ∧ w < v ∧ ∀ x ∈ rows v, ∀ y ∈ cols v,
      x ∈ rows u ∧ y ∈ cols u ∨ x ∈ rows w ∧ y ∈ cols w

lemma positive {α : Type} [Fintype α] {s : Finset α} (h : s.Nonempty) : 0 < mass s := by
  have hn : Nonempty α := h.to_subtype.map Subtype.val
  exact mul_pos (by exact_mod_cast card_pos.mpr h)
    (inv_pos.mpr (by exact_mod_cast Fintype.card_pos))

variable [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M] {r h δ : ℚ}

structure Costs (M : Type) [Fintype M] (t : ℕ) (r h δ : ℚ) : Prop where
  pos : 0 < t
  spread : 0 ≤ r
  room : 2*r ≤ Fintype.card M
  minCell : 0 < h
  nonneg : 0 ≤ δ
  columns : 8^t*h ≤ δ
  rows : r^t ≤ δ*(Fintype.card M : ℚ)^t

variable (G : Graph M S D) {X : Finset (Row I M)} {Y : Finset (Table I M)}

/-- Every earlier vertex is usable throughout its current live product. -/
def Ready (b t : ℕ) (X : Finset (Row I M)) (Y : Finset (Table I M)) :=
  ∀ v : Fin D, v.val < b → Good S t (X ∩ G.rows v) (Y ∩ G.cols v)

lemma advance (v : Fin D) (old : Ready G v.val t X Y)
    {A : Finset (Row I M)} {B : Finset (Table I M)}
    (an : A.Nonempty) (bn : B.Nonempty)
    (sa : A ⊆ X ∩ G.rows v) (sb : B ⊆ Y ∩ G.cols v) :
    Next S t A B := by
  rcases G.edges v with ⟨o,ok⟩ | ⟨u,w,hu,hw,cover⟩
  · exact .inl ⟨o,fun x hx y hy => ok x (mem_inter.mp (sa hx)).2 y (mem_inter.mp (sb hy)).2⟩
  have take (c : Fin D) (hc : c < v)
      (large : mass A ≤ 2 * mass (A ∩ G.rows c) ∧ mass B ≤ 2 * mass (B ∩ G.cols c)) :
      Next S t A B := by
    refine .inr ⟨_, inter_subset_left, _, inter_subset_left, large.1, large.2,
      (old c hc).shrink ?_ ?_⟩
    · exact inter_subset_inter (sa.trans inter_subset_left) Subset.rfl
    · exact inter_subset_inter (sb.trans inter_subset_left) Subset.rfl
  exact (half an bn (fun x hx y hy =>
    cover x (mem_inter.mp (sa hx)).2 y (mem_inter.mp (sb hy)).2)).elim (take u hu) (take w hw)

lemma process (v : Fin D) (old : Ready G v.val t X Y)
    (cost : Costs M t r h δ) (range : FullRange I M r h)
    (law : Moment (Cylinder (I := I) (M := M) t) t) :
    ∃ E F, mass E ≤ δ ∧ mass F ≤ δ ∧ Ready G (v.val + 1) t (X \ E) (Y \ F) := by
  classical
  let U := X ∩ G.rows v
  let V := Y ∩ G.cols v
  obtain ⟨E,he,support⟩ := prune U cost.spread
    (by linarith [cost.room,cost.spread]) cost.nonneg cost.rows
  obtain ⟨F,hf,dense⟩ := clean law V cost.minCell.le
  refine ⟨E,F,he,hf.trans cost.columns,?_⟩
  intro w hw
  rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hw) with prev | eq
  · exact (old w prev).shrink (inter_subset_inter sdiff_subset Subset.rfl)
      (inter_subset_inter sdiff_subset Subset.rfl)
  have eq' := Fin.ext eq
  subst w
  intro x hx
  obtain ⟨hx',xr⟩ := mem_inter.mp hx
  obtain ⟨xl,xe⟩ := mem_sdiff.mp hx'
  obtain ⟨A,J,xa,sa,k,fixed,spread⟩ := support x (mem_inter.mpr ⟨xl,xr⟩) xe
  refine ⟨J,k,?_⟩
  intro y hy
  obtain ⟨hy',yr⟩ := mem_inter.mp hy
  obtain ⟨yl,yf⟩ := mem_sdiff.mp hy'
  let C := univ.filter fun z => Agree J (read x z) (read x y)
  have cyl : Cylinder t C := ⟨J,x,read x y,k,fun z => by simp [C]⟩
  have yv : y ∈ V := mem_inter.mpr ⟨yl,yr⟩
  have yc : y ∈ C := mem_filter.mpr ⟨mem_univ _, fun _ _ => rfl⟩
  have thick := dense C cyl y yv yc yf
  have step := advance G v old ⟨x,xa⟩ ⟨y,mem_inter.mpr ⟨yv,yc⟩⟩ sa inter_subset_left
  refine state range cost.spread (positive ⟨x,xa⟩) thick fixed spread k ?_ step
  intro a ha b hb i hi
  have agree : Agree J (read x b) (read x y) := (mem_filter.mp (mem_inter.mp hb).2).2
  exact (congrArg (b i) (fixed a ha x xa i hi)).trans (agree i hi)

#print axioms process
end Localize
