import Low
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Fin

/- For a budget measured in fixed cells per term, we construct
   a single list valid for every board and every commutative coefficient ring.
   The order is used only to choose the next contestant or scan position. -/

open Finset
open scoped Classical
noncomputable section
namespace Rectangles
namespace Cube

variable {I : Type*}
variable {W : Cube I} {a b : I} {bit : Prop}

def refines (Z W : Cube I) :=
  ∀ ⦃x y : I⦄ ⦃q : Prop⦄, W.has x y q → Z.has x y q

def turn (W : Cube I) : Cube I :=
  ⟨W.cells.image Prod.swap, fun x y => ¬W.want y x⟩

lemma mem_turn : (a,b) ∈ W.turn.cells ↔ (b,a) ∈ W.cells := by
  constructor
  · intro h
    obtain ⟨⟨x,y⟩,he,e⟩ := mem_image.mp h
    have hh := congrArg Prod.swap e
    simp only [Prod.swap_swap] at hh
    change (x,y) = (b,a) at hh
    exact hh ▸ he
  exact fun h => mem_image.mpr ⟨(b,a),h,rfl⟩

@[simp] lemma turn_turn : W.turn.turn = W := by
  have he : W.turn.turn.cells = W.cells := by ext ⟨x,y⟩; simp only [mem_turn]
  have hf : W.turn.turn.want = W.want := by funext x y; simp [turn]
  exact congrArg₂ Cube.mk he hf

@[simp] lemma card_turn : W.turn.cells.card = W.cells.card :=
  card_image_of_injective _ (fun _ _ h => by simpa using congrArg Prod.swap h)

@[simp] lemma turn_true : W.turn.has b a True ↔ W.has a b False := by
  simp only [has, mem_turn]
  simp only [turn, iff_true, iff_false]

@[simp] lemma turn_false : W.turn.has b a False ↔ W.has a b True := by
  simp only [has, mem_turn]
  simp only [turn, iff_true, iff_false, not_not]

lemma turn_legal (hl : W.legal) : W.turn.legal := by
  rcases hl with ⟨i,h⟩ | ⟨i,h⟩ | ⟨i,j,k,l,p,q,r,s⟩
  · exact Or.inr (Or.inl ⟨i,fun b => turn_false.mpr (h b)⟩)
  · exact Or.inl ⟨i,fun a => turn_true.mpr (h a)⟩
  exact Or.inr (Or.inr ⟨l,k,i,j,turn_true.mpr q,turn_false.mpr s,
    turn_false.mpr p,turn_true.mpr r⟩)

def dual (X : Board I) : Board I := fun x y => ¬X y x

lemma value_turn (K : Type*) [CommRing K] (W : Cube I) (X : Board I) :
    W.turn.value K X = W.value K (dual X) := by
  have he : W.turn.fits X ↔ W.fits (dual X) := by
    constructor
    · intro h x y e
      have hh := not_congr (h y x (mem_turn.mpr e))
      simpa [turn,dual] using hh
    intro h x y e
    have hh := not_congr (h y x (mem_turn.mp e))
    simpa [turn,dual] using hh
  simp only [value,he]

def cover (W : Cube I) (D : ℕ) :=
  ∃ L : List (Cube I), (∀ Z ∈ L, Z.legal ∧ Z.cells.card ≤ D) ∧
    ∀ (K : Type) [CommRing K] (X : Board I), (L.map (fun Z => Z.value K X)).sum = W.value K X

variable {D : ℕ}
lemma turn_cover (h : W.cover D) : W.turn.cover D := by
  obtain ⟨L,hL,h⟩ := h
  refine ⟨L.map turn,?_,?_⟩
  · intro Z hz
    obtain ⟨Y,hy,rfl⟩ := List.mem_map.mp hz
    exact ⟨turn_legal (hL Y hy).1,by simpa using (hL Y hy).2⟩
  intro K _ X
  simpa only [List.map_map,Function.comp_def,value_turn] using h K (dual X)

lemma leaf (hl : W.legal) (hd : W.cells.card ≤ D) : W.cover D := by
  exact ⟨[W],by simp [hl,hd],by simp⟩

variable [DecidableEq I]
def ask (W : Cube I) (a b : I) (bit : Prop) : Cube I :=
  ⟨insert (a,b) W.cells,fun x y => if (x,y) = (a,b) then bit else W.want x y⟩

lemma knew (W : Cube I) (a b : I) (bit : Prop) : (W.ask a b bit).has a b bit := by
  simp [has,ask]

lemma kept (he : (a,b) ∉ W.cells) (bit : Prop) : (W.ask a b bit).refines W := by
  intro x y q h
  have hn : (x,y) ≠ (a,b) := fun e => he (e ▸ h.1)
  exact ⟨mem_insert_of_mem h.1,by simpa only [ask,if_neg hn] using h.2⟩

lemma cost (he : (a,b) ∉ W.cells) (bit : Prop) :
    (W.ask a b bit).cells.card = W.cells.card + 1 := card_insert_of_not_mem he

lemma split (he : (a,b) ∉ W.cells)
    (t : (W.ask a b True).cover D) (f : (W.ask a b False).cover D) : W.cover D := by
  obtain ⟨L,hl,pl⟩ := t
  obtain ⟨R,hr,pr⟩ := f
  refine ⟨L ++ R,?_,?_⟩
  · intro Z hz
    exact (List.mem_append.mp hz).elim (hl Z) (hr Z)
  intro K _ X
  rw [List.map_append,List.sum_append,pl,pr]
  have eq (q : Prop) : (W.ask a b q).fits X ↔ W.fits X ∧ (X a b ↔ q) := by
    constructor
    · intro h
      refine ⟨fun x y e => ?_,read h (knew _ _ _ _)⟩
      exact read h (kept he q (show W.has x y (W.want x y) from ⟨e,Iff.rfl⟩))
    rintro ⟨h,hq⟩ x y e
    by_cases hh : (x,y) = (a,b)
    · obtain ⟨rfl,rfl⟩ := Prod.mk.inj hh
      simpa [ask] using hq
    simpa only [ask,if_neg hh] using h x y ((mem_insert.mp e).resolve_left hh)
  by_cases hab : X a b <;> simp [value,eq,hab]

section Scan
variable {J : Type*} [LinearOrder J] [Fintype J]

def pending (Z : Cube J) (i : J) := univ.filter (fun j => ¬Z.has i j True)

def ready (Z : Cube J) (i : J) :=
  ∀ j, Z.has i j True ∨ ∃ c d, j < d ∧ Z.has c j True ∧ Z.has c d False

lemma scan (k : ℕ) (Z : Cube J) (i : J) (hr : Z.ready i)
    (hd : Z.cells.card + (Z.pending i).card ≤ D) (hk : (Z.pending i).card ≤ k) :
    Z.cover D := by
  induction k generalizing Z with
  | zero =>
    have he := card_eq_zero.mp (by omega : (Z.pending i).card = 0)
    have hi : Z.row i := by
      intro j
      by_contra h
      have hm : j ∈ Z.pending i := mem_filter.mpr ⟨mem_univ _,h⟩
      simp [he] at hm
    exact leaf (Or.inl ⟨i,hi⟩) (by omega)
  | succ k ih =>
    by_cases hn : (Z.pending i).Nonempty
    · let j := (Z.pending i).max' hn
      have hj : j ∈ Z.pending i := max'_mem _ _
      have miss := (mem_filter.mp hj).2
      obtain ⟨c,d,hlt,hcj,hcd⟩ := (hr j).resolve_left miss
      have win : Z.has i d True := by
        by_contra hf
        have hh : d ∈ Z.pending i := mem_filter.mpr ⟨mem_univ _,hf⟩
        exact (not_lt_of_ge (le_max' _ _ hh)) hlt
      have stop (T : Cube J) (keeps : T.refines Z) (bad : T.has i j False)
          (bound : T.cells.card ≤ D) : T.cover D :=
        leaf (Or.inr (Or.inr ⟨c,i,j,d,keeps hcj,keeps hcd,bad,keeps win⟩)) bound
      by_cases he : (i,j) ∈ Z.cells
      · have neg : ¬ Z.want i j := fun h => miss ⟨he,iff_true_intro h⟩
        exact stop Z (fun _ _ _ h => h) ⟨he,iff_false_intro neg⟩ (by omega)
      have size := card_erase_add_one hj
      apply split he
      · let T := Z.ask i j True
        have keep : T.refines Z := kept he _
        have sub : T.pending i ⊆ (Z.pending i).erase j := by
          intro x hx
          have h := (mem_filter.mp hx).2
          refine mem_erase.mpr ⟨?_,mem_filter.mpr ⟨mem_univ _,fun v => h (keep v)⟩⟩
          rintro rfl
          exact h (knew _ _ _ _)
        have ht : T.ready i := by
          intro b
          rcases hr b with hb | ⟨s,t,hlt,h1,h2⟩
          · exact Or.inl (keep hb)
          exact Or.inr ⟨s,t,hlt,keep h1,keep h2⟩
        have hf := card_le_card sub
        have hc : T.cells.card = Z.cells.card + 1 := cost he _
        exact ih T ht (by omega) (by omega)
      · apply stop _ (kept he _) (knew _ _ _ _)
        rw [cost he]
        omega
    exact ih Z hr hd (by simp [not_nonempty_iff_eq_empty.mp hn])
end Scan


section Walk
variable {J : Type*} [LinearOrder J]
variable {A B : Finset J} {Z T : Cube J} {i j : J}

def first (i : J) (A : Finset J) := i ∈ A ∧ ∀ x ∈ A, i ≤ x
def tailSet (A : Finset J) := ∀ x ∉ A, ∀ a ∈ A, x < a

-- Every deleted column lost to the current first row or a row later defeated.
def history (Z : Cube J) (A B : Finset J) :=
  ∀ b ∉ B, ∃ c, Z.has c b True ∧ (first c A ∨ ∃ d, b < d ∧ Z.has c d False)

structure Live (Z : Cube J) (A B : Finset J) : Prop where
  rows : A.Nonempty
  cols : B.Nonempty
  rs : tailSet A
  cs : tailSet B
  rh : Z.history A B
  ch : Z.turn.history B A
  fresh : ∀ a ∈ A, ∀ b ∈ B, (a,b) ∉ Z.cells

lemma turn_live (h : Z.Live A B) : Z.turn.Live B A :=
  ⟨h.cols,h.rows,h.cs,h.rs,h.ch,by simpa using h.rh,
    fun b hb a ha e => h.fresh a ha b hb (mem_turn.mp e)⟩

lemma first_eq (hi : first i A) (hj : first j A) : i = j :=
  le_antisymm (hi.2 j hj.1) (hj.2 i hi.1)

lemma tail_erase (hs : tailSet B) (hj : first j B) : tailSet (B.erase j) := by
  intro x hx a ha
  obtain ⟨hne,ha⟩ := mem_erase.mp ha
  by_cases h : x = j
  · exact h.symm ▸ lt_of_le_of_ne (hj.2 a ha) hne.symm
  exact hs x (fun e => hx (mem_erase.mpr ⟨h,e⟩)) a ha

lemma old_columns (h : Z.Live A B) (hi : first i A) (keep : T.refines Z)
    (win : T.has i j True) : T.history A (B.erase j) := by
  intro b hb
  by_cases e : b = j
  · exact ⟨i,e.symm ▸ win,Or.inl hi⟩
  obtain ⟨c,hc,hc'⟩ := h.rh b (fun t => hb (mem_erase.mpr ⟨e,t⟩))
  refine ⟨c,keep hc,?_⟩
  rcases hc' with hc' | ⟨d,hlt,hd⟩
  · exact Or.inl hc'
  exact Or.inr ⟨d,hlt,keep hd⟩

lemma old_rows (h : Z.Live A B) (hi : first i A) (hj : first j B) (keep : T.refines Z)
    (win : T.has i j True) : T.turn.history (B.erase j) A := by
  intro a ha
  obtain ⟨c,hc,hc'⟩ := h.ch a ha
  refine ⟨c,turn_true.mpr (keep (turn_true.mp hc)),Or.inr ?_⟩
  rcases hc' with hc' | ⟨d,hlt,hd⟩
  · rw [first_eq hc' hj]
    exact ⟨i,h.rs a ha i hi.1,turn_false.mpr win⟩
  exact ⟨d,hlt,turn_false.mpr (keep (turn_false.mp hd))⟩

variable [Fintype J]

def plan (m : ℕ) (J : Type*) [LinearOrder J] [Fintype J] :=
  ∀ (Z : Cube J) (A B : Finset J), Z.Live A B →
    Z.cells.card + A.card + B.card ≤ 2 * Fintype.card J →
    A.card + B.card ≤ m → Z.cover (3 * Fintype.card J - 2)

lemma advance {m : ℕ} (ih : plan m J) (h : Z.Live A B) (hi : first i A) (hj : first j B)
    (bound : Z.cells.card + A.card + B.card ≤ 2 * Fintype.card J)
    (fuel : A.card + B.card ≤ m + 1) (keep : T.refines Z) (win : T.has i j True)
    (costs : T.cells.card = Z.cells.card + 1)
    (fresh : ∀ a ∈ A, ∀ b ∈ B.erase j, (a,b) ∉ T.cells) :
    T.cover (3 * Fintype.card J - 2) := by
  have past := old_columns h hi keep win
  have del := card_erase_add_one hj.1
  by_cases hn : (B.erase j).Nonempty
  · have next : T.Live A (B.erase j) :=
      ⟨h.rows,hn,h.rs,tail_erase h.cs hj,past,old_rows h hi hj keep win,fresh⟩
    exact ih _ _ _ next (by omega) (by omega)
  have endB := not_nonempty_iff_eq_empty.mp hn
  have ready : T.ready i := by
    intro b
    obtain ⟨c,hc,hc'⟩ := past b (by simp [endB])
    rcases hc' with hc' | ⟨d,hlt,hd⟩
    · exact Or.inl ((first_eq hc' hi) ▸ hc)
    exact Or.inr ⟨c,d,hlt,hc,hd⟩
  have sub : T.pending i ⊆ univ.erase j := by
    intro b hb
    refine mem_erase.mpr ⟨?_,mem_univ _⟩
    exact fun e => (mem_filter.mp hb).2 (e.symm ▸ win)
  have hs := card_le_card sub
  have hp := card_erase_add_one (mem_univ j)
  rw [card_univ] at hp
  have ha := card_pos.mpr h.rows
  exact scan _ _ _ ready (by omega) hs

omit [LinearOrder J] [Fintype J] in
lemma turn_kept (keep : T.refines Z) : T.turn.refines Z.turn := by
  intro a b q h
  have old := keep (show Z.has b a (Z.want b a) from ⟨mem_turn.mp h.1,Iff.rfl⟩)
  exact ⟨mem_turn.mpr old.1,(not_congr old.2).trans h.2⟩

lemma play (m : ℕ) : plan m J := by
  induction m with
  | zero =>
    intro Z A B h _ hk
    have pos := card_pos.mpr h.rows
    omega
  | succ m ih =>
    intro Z A B h bound hk
    let i := A.min' h.rows
    let j := B.min' h.cols
    have hi : first i A := ⟨min'_mem _ _,fun _ => min'_le _ _⟩
    have hj : first j B := ⟨min'_mem _ _,fun _ => min'_le _ _⟩
    have fresh := h.fresh i hi.1 j hj.1
    apply split fresh
    · apply advance ih h hi hj bound hk (kept fresh _) (knew _ _ _ _) (cost fresh _)
      intro a ha b hb e
      obtain ⟨hne,hb⟩ := mem_erase.mp hb
      exact (mem_insert.mp e).elim (fun eq => hne (congrArg Prod.snd eq)) (h.fresh a ha b hb)
    · suffices (Z.ask i j False).turn.cover (3 * Fintype.card J - 2) by
        simpa only [turn_turn] using turn_cover this
      apply advance ih (turn_live h) hj hi _ _ (turn_kept (kept fresh _))
        (turn_true.mpr (knew _ _ _ _)) _ _
      · rw [card_turn]
        omega
      · omega
      · rw [card_turn,card_turn,cost fresh]
      · intro b hb a ha e
        obtain ⟨hne,ha⟩ := mem_erase.mp ha
        exact (mem_insert.mp (mem_turn.mp e)).elim
          (fun eq => hne (congrArg Prod.fst eq)) (h.fresh a ha b hb)

def blank (J : Type*) : Cube J := ⟨∅,fun _ _ => False⟩

theorem upper (p : J) :
    ∃ L : List (Cube J), (∀ Z ∈ L, Z.legal ∧ Z.cells.card ≤ 3 * Fintype.card J - 2) ∧
      ∀ (K : Type) [CommRing K] (X : Board J), (L.map (fun Z => Z.value K X)).sum = 1 := by
  have live : (blank J).Live univ univ :=
    ⟨⟨p,mem_univ p⟩,⟨p,mem_univ p⟩,by simp [tailSet],by simp [tailSet],
      by simp [history],by simp [history],by simp [blank]⟩
  obtain ⟨L,hL,he⟩ := play _ _ _ _ live (by simp [blank,two_mul]) le_rfl
  exact ⟨L,hL,fun K _ X => by rw [he]; simp [value,fits,blank]⟩

#print axioms split
#print axioms scan
#print axioms play
#print axioms upper

end Walk
end Cube

-- The identity may be supplied as its already merged list.
def possible (n d : ℕ) (K : Type) [CommRing K] :=
  ∃ (m : ℕ) (c : Fin m → K) (W : Fin m → Cube (Fin n)),
    (∀ j, (W j).legal ∧ (c j ≠ 0 → (W j).cells.card ≤ d)) ∧
    ∀ X, (∑ j, c j * (W j).value K X) = 1

theorem exact_degree (n d : ℕ) (pos : 0 < n) (K : Type) [CommRing K] [Nontrivial K] :
    possible n d K ↔ 3 * n - 2 ≤ d := by
  let p : Fin n := ⟨0,pos⟩
  constructor
  · rintro ⟨m,c,W,spec,eq⟩
    obtain ⟨j,_,hc,hd⟩ := lower p univ c W (fun j _ => (spec j).1) eq
    rw [Fintype.card_fin] at hd
    exact hd.trans ((spec j).2 hc)
  intro hd
  obtain ⟨L,hL,eq⟩ := Cube.upper p
  refine ⟨L.length,fun _ => 1,L.get,?_,?_⟩
  · intro j
    obtain ⟨hl,hb⟩ := hL _ (L.get_mem j)
    rw [Fintype.card_fin] at hb
    exact ⟨hl,fun _ => hb.trans hd⟩
  intro X
  have he := congrArg (fun l => (l.map (fun Z : Cube (Fin n) => Z.value K X)).sum)
    (List.ofFn_get L)
  simpa only [one_mul,List.map_ofFn,List.sum_ofFn,Function.comp_def] using he.trans (eq K X)

#print axioms exact_degree

end Rectangles
