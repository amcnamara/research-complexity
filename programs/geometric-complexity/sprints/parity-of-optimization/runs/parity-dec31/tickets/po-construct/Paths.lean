import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.ToLin
import Mathlib.Tactic.Ring

/- Mixed slope lists. All paths use exactly one chosen edge per covered cell.
   The two endpoint responses are kept separate from the error subspace. -/
namespace MixedLists

open Finset
abbrev B := ZMod 2
abbrev Word (m : ℕ) := Fin m → B
abbrev Mat (m n : ℕ) := Matrix (Fin m) (Fin n) B

variable {m k : ℕ}

def outer (x y : Word m) : Mat m m := Matrix.of (fun i j => x i * y j)

def dx (x : ℕ → Word m) (k : ℕ) : Mat m k :=
  Matrix.of (fun i j => x (j.val+1) i - x j.val i)

def dy (y : ℕ → Word m) (k : ℕ) : Mat k m :=
  Matrix.of (fun i j => y i.val j - y k j)

theorem rectangle (a b c d : Word m) :
    outer a c - outer a d - (outer b c - outer b d) = outer (a-b) (c-d) := by
  ext i j
  simp only [outer, Matrix.of_apply, Matrix.sub_apply, Pi.sub_apply]
  ring

/-- Walk x₀, y₀, x₁, y₁, ..., xₖ, yₖ. L,R are the actual vertex responses. -/
theorem telescope (U : Submodule B (Mat m m)) (x y : ℕ → Word m)
    (L R : ℕ → Mat m m)
    (along : ∀ i ≤ k, outer (x i) (y i) - L i - R i ∈ U)
    (across : ∀ i < k, outer (x (i+1)) (y i) - L (i+1) - R i ∈ U) :
    dx x k * dy y k - (outer (x 0) (y k) - L 0 - R k) ∈ U := by
  let e := fun i j => outer (x i) (y j) - L i - R j
  have h : (∑ i ∈ range k, (e (i+1) i - e i i)) - e k k ∈ U := by
    refine U.sub_mem (U.sum_mem ?_) (along k le_rfl)
    exact fun i hi => U.sub_mem (across i (mem_range.mp hi)) (along i (mem_range.mp hi).le)
  have eq : dx x k * dy y k - (outer (x 0) (y k) - L 0 - R k) =
      (∑ i ∈ range k, (e (i+1) i - e i i)) - e k k := by
    ext a b
    let f := fun i => L i a b - x i a * y k b
    let g := fun i => (x (i+1) a - x i a) * (y i b - y k b)
    have step : ∀ i, g i = (e (i+1) i - e i i) a b + (f (i+1) - f i) := by
      intro i
      simp only [e, f, g, outer, Matrix.of_apply, Matrix.sub_apply]
      ring
    have prod : (dx x k * dy y k) a b = ∑ i ∈ range k, g i := by
      rw [Matrix.mul_apply, ← Fin.sum_univ_eq_sum_range]
      rfl
    rw [Matrix.sub_apply, prod]
    conv_rhs => rw [Matrix.sub_apply, Matrix.sum_apply]
    simp_rw [step]
    rw [sum_add_distrib, sum_range_sub]
    simp only [e, f, outer, Matrix.of_apply, Matrix.sub_apply]
    ring
  rw [eq]
  exact h

/-- For a fixed product T, one reference left inverse records the k-by-k
    change of basis. It need only work on the image of T. -/
theorem recover (X : Mat m k) (Y : Mat k m) (T : Mat m m)
    (A : Mat m k) (D : Mat k m) (J : Mat m k)
    (ht : X * Y = T) (proj : A * D * T = T) (right : Y * J = 1) :
    A * (D * X) = X := by
  rw [← Matrix.mul_assoc]
  calc
    _ = A * D * X * (Y * J) := by rw [right, Matrix.mul_one]
    _ = A * D * (X * Y) * J := by simp only [Matrix.mul_assoc]
    _ = X := by rw [ht, proj, ← ht, Matrix.mul_assoc, right, Matrix.mul_one]

/-- Arbitrary path family from one start. The endpoint node determines
    'center'. The factors and endpoint together identify a path. -/
theorem count {P V : Type} [Fintype P] [Fintype V]
    (U : Submodule B (Mat m m)) [Fintype U]
    (last : P → V) (center : V → Mat m m) (X : P → Mat m k) (Y : P → Mat k m)
    (res : ∀ p, X p * Y p - center (last p) ∈ U)
    (left : ∀ p, ∃ D : Mat k m, D * X p = 1)
    (right : ∀ p, ∃ J : Mat m k, Y p * J = 1)
    (unique : ∀ p q, last p = last q → X p = X q → Y p = Y q → p = q) :
    Fintype.card P ≤ Fintype.card V * Fintype.card U * 2^(k*k) := by
  classical
  let T := fun p => X p * Y p
  have ref : ∀ t : Mat m m, ∃ A : Mat m k, ∃ D : Mat k m,
      (∃ p, T p = t) → A * D * t = t := by
    intro t
    by_cases h : ∃ p, T p = t
    · obtain ⟨p, rfl⟩ := h
      obtain ⟨D, hD⟩ := left p
      refine ⟨X p, D, fun _ => ?_⟩
      unfold T
      rw [← Matrix.mul_assoc, Matrix.mul_assoc (X p) D, hD, Matrix.mul_one]
    · exact ⟨0, 0, fun hh => (h hh).elim⟩
  choose A D hD using ref
  let tag : P → Mat k k := fun p => D (T p) * X p
  have readX : ∀ p, A (T p) * tag p = X p := by
    intro p
    obtain ⟨J, hJ⟩ := right p
    exact recover (X p) (Y p) (T p) _ _ J rfl (hD (T p) ⟨p, rfl⟩) hJ
  let offset : P → U := fun p => ⟨_, res p⟩
  let code : P → (V × U) × Mat k k := fun p => ((last p, offset p), tag p)
  have inj : Function.Injective code := by
    intro p q h
    obtain ⟨h1,h2⟩ := Prod.mk.inj h
    obtain ⟨he,hz⟩ := Prod.mk.inj h1
    have ht : T p = T q := by
      have hz' : T p - center (last p) = T q - center (last q) :=
        congrArg Subtype.val hz
      rw [he] at hz'
      exact sub_left_injective hz'
    have hx : X p = X q := by rw [← readX p, ht, h2, readX]
    apply unique p q he hx
    obtain ⟨L,hL⟩ := left q
    unfold T at ht
    rw [hx] at ht
    have hy := congrArg (fun Z => L * Z) ht
    simpa only [← Matrix.mul_assoc, hL, Matrix.one_mul] using hy
  have bound := Fintype.card_le_of_injective code inj
  have card : Fintype.card (Mat k k) = 2^(k*k) := by
    change Fintype.card (Fin k → Fin k → B) = _
    rw [Fintype.card_fun, Fintype.card_fun, ZMod.card, Fintype.card_fin, pow_mul]
  simpa only [Fintype.card_prod, card] using bound

/-- Given the starting row and final column, the two factors recover
    every visited word, even when a word has several response vertices. -/
theorem labels {x y x' y' : ℕ → Word m}
    (first : x 0 = x' 0) (last : y k = y' k)
    (hx : dx x k = dx x' k) (hy : dy y k = dy y' k) :
    ∀ i ≤ k, x i = x' i ∧ y i = y' i := by
  have row : ∀ i ≤ k, x i = x' i := by
    intro i
    induction i with
    | zero => exact fun _ => first
    | succ i ih =>
      intro hi
      have prev := ih (by omega)
      funext a
      have step := congrArg (fun A : Mat m k => A a ⟨i, hi⟩) hx
      simp only [dx, Matrix.of_apply, prev, sub_left_inj] at step
      exact step
  intro i hi
  refine ⟨row i hi, ?_⟩
  rcases hi.eq_or_lt with rfl | h
  · exact last
  funext a
  have d := congrArg (fun A : Mat k m => A ⟨i,h⟩ a) hy
  simp only [dy, Matrix.of_apply, last, sub_left_inj] at d
  exact d

/-- Numerical contradiction for a branching family with enough choices. -/
theorem gap {r m k : ℕ} (pos : 0 < k) (budget : 2*m + r ≤ k*k) :
    2^(2*m) * 2^r * 2^(k*k) < (2^k : ℕ)^(2*k+1) := by
  rw [← pow_add, ← pow_add, ← pow_mul]
  apply Nat.pow_lt_pow_right (by decide)
  have eq : k * (2*k+1) = k*k + k*k + k := by ring
  omega

/-- Every nonempty subfamily has a low degree incident vertex. Here
    'V' may include unused labels and 'E' is a set of distinct cells. -/
theorem prune {V E : Type} [DecidableEq V] [DecidableEq E]
    (v : Finset V) (edges : Finset E) (inc : V → E → Prop) [∀ a, DecidablePred (inc a)]
    (d : ℕ)
    (low : ∀ t ⊆ edges, t.Nonempty → ∃ a ∈ v, (t.filter (inc a)).Nonempty ∧
      (t.filter (inc a)).card ≤ d) :
    edges.card ≤ v.card * d := by
  induction v using Finset.strongInductionOn generalizing edges with
  | _ v ih =>
    by_cases h : edges.Nonempty
    · obtain ⟨a,ha,_,bd⟩ := low edges (by rfl) h
      let rem := edges \ edges.filter (inc a)
      have small : rem.card ≤ (v.erase a).card * d := by
        apply ih _ (erase_ssubset ha)
        intro t ht nt
        obtain ⟨b,hb,⟨e,he⟩,be⟩ := low t (ht.trans sdiff_subset) nt
        refine ⟨b, mem_erase.mpr ⟨?_,hb⟩, ⟨e,he⟩, be⟩
        intro eq
        subst b
        obtain ⟨ht',hi'⟩ := mem_filter.mp he
        obtain ⟨hin,hout⟩ := mem_sdiff.mp (ht ht')
        exact hout (mem_filter.mpr ⟨hin, hi'⟩)
      have split : rem.card + (edges.filter (inc a)).card = edges.card :=
        card_sdiff_add_card_eq_card (filter_subset _ _)
      have cnt := congrArg (fun i : ℕ => i*d) (card_erase_add_one ha)
      dsimp only at cnt
      rw [Nat.succ_mul] at cnt
      omega
    · rw [not_nonempty_iff_eq_empty.mp h, card_empty]
      exact Nat.zero_le _

#print axioms rectangle
#print axioms telescope
#print axioms recover
#print axioms count
#print axioms labels
#print axioms gap
#print axioms prune


/- Independent prefixes and the supply of admissible next words. -/

def incs (x : ℕ → Word m) (k : ℕ) : Fin k → Word m :=
  fun i => x (i.val+1) - x i.val

set_option maxHeartbeats 500000 in
lemma liDy {y : ℕ → Word m} (hy : LinearIndependent B (incs y k)) :
    LinearIndependent B (dy y k).transpose.col := by
  let spanY := Submodule.span B (Set.range (dy y k).transpose.col)
  have contains : ∀ i ≤ k, y i - y k ∈ spanY := by
    intro i hi
    rcases hi.eq_or_lt with rfl | h
    · simp
    · exact Submodule.subset_span ⟨⟨i,h⟩, rfl⟩
  have incl : Submodule.span B (Set.range (incs y k)) ≤ spanY := by
    apply Submodule.span_le.mpr
    rintro z ⟨i,rfl⟩
    have hm := spanY.sub_mem (contains (i.val+1) i.isLt) (contains i.val i.isLt.le)
    rw [sub_sub_sub_cancel_right] at hm
    exact hm
  exact linearIndependent_iff_card_le_finrank_span.mpr
    ((finrank_span_eq_card hy).symm.le.trans (Submodule.finrank_mono incl))

lemma hasInverse {X : Mat m k} (hx : LinearIndependent B X.col) :
    ∃ D : Mat k m, D * X = 1 := by
  have inj : Function.Injective (Matrix.toLin' X) := Matrix.mulVec_injective_iff.mpr hx
  obtain ⟨f,hf⟩ := (Matrix.toLin' X).exists_leftInverse_of_injective (LinearMap.ker_eq_bot.mpr inj)
  refine ⟨Matrix.toLin'.symm f, (Matrix.toLin' (m := Fin k) (n := Fin k) (R := B)).injective ?_⟩
  rw [Matrix.toLin'_mul, LinearEquiv.apply_symm_apply, Matrix.toLin'_one, hf]

lemma sample {α : Type} {d : ℕ} {s : Finset α} (h : d ≤ s.card) :
    ∃ f : Fin d → α, Function.Injective f ∧ ∀ i, f i ∈ s := by
  obtain ⟨u⟩ : Nonempty (Fin d ↪ ↥s) := by
    apply Function.Embedding.nonempty_iff_card_le.mpr
    simpa using h
  exact ⟨fun i => (u i).val, Subtype.val_injective.comp u.injective, fun i => (u i).property⟩

lemma options {α : Type} {l : ℕ} (hl : l < k) (s : Finset α)
    (degree : 2^(k+1) ≤ s.card) (label : α → Word m) (inj : Set.InjOn label ↑s)
    (x : ℕ → Word m) :
    ∃ f : Fin (2^k) → α, Function.Injective f ∧ ∀ i, f i ∈ s ∧
      label (f i) - x l ∉ Submodule.span B (Set.range (incs x l)) := by
  classical
  let bad := univ.image (fun c : Word l => (∑ i, c i • incs x l i) + x l)
  have few : bad.card ≤ 2^k := by
    have h := card_image_le (s := univ) (f := fun c : Word l => (∑ i, c i • incs x l i) + x l)
    apply h.trans
    rw [card_univ, Fintype.card_fun, ZMod.card, Fintype.card_fin]
    exact Nat.pow_le_pow_right (by decide) hl.le
  have plenty : 2^k ≤ (s.image label \ bad).card := by
    have h := card_le_card_sdiff_add_card (s := s.image label) (t := bad)
    rw [card_image_iff.mpr inj] at h
    rw [pow_succ] at degree
    omega
  obtain ⟨g,hg,mem⟩ := sample plenty
  have choices : ∀ i, ∃ a ∈ s, label a = g i :=
    fun i => mem_image.mp (mem_sdiff.mp (mem i)).1
  choose f hf hfg using choices
  refine ⟨f, fun i j e => hg ((hfg i).symm.trans ((congrArg label e).trans (hfg j))), ?_⟩
  intro i
  refine ⟨hf i, fun h => (mem_sdiff.mp (mem i)).2 ?_⟩
  obtain ⟨c,hc⟩ := (Submodule.mem_span_range_iff_exists_fun B).mp h
  exact mem_image.mpr ⟨c,mem_univ _,by rw [hc,sub_add_cancel,hfg]⟩

lemma extendLI {x y : ℕ → Word m} (h : LinearIndependent B (incs x k))
    (same : ∀ i ≤ k, y i = x i)
    (fresh : y (k+1) - x k ∉ Submodule.span B (Set.range (incs x k))) :
    LinearIndependent B (incs y (k+1)) := by
  have a : Fin.init (incs y (k+1)) = incs x k := by
    funext i
    change y (i.val+1) - y i.val = x (i.val+1) - x i.val
    rw [same _ i.isLt, same _ i.isLt.le]
  rw [linearIndependent_fin_succ', a]
  refine ⟨h, ?_⟩
  change y (k+1) - y k ∉ _
  rwa [same k le_rfl]

#print axioms liDy
#print axioms hasInverse
#print axioms options
#print axioms extendLI


/- A cell is one pair of words, independently of its two chosen responses.
   Its row and column vertices include the response as part of the vertex. -/

abbrev Cell (m : ℕ) := Word m × Word m
abbrev Vertex (m : ℕ) := Word m × Mat m m
abbrev Responses (m : ℕ) := Cell m → Mat m m

def row (L : Responses m) (e : Cell m) : Vertex m := (e.1, L e)
def col (R : Responses m) (e : Cell m) : Vertex m := (e.2, R e)

variable {E : Finset (Cell m)} {L R : Responses m} {start : Vertex m}

def fibre (E : Finset (Cell m)) (f : Cell m → Vertex m) (a : Vertex m) :=
  E.filter (fun e => f e = a)

def Dense (E : Finset (Cell m)) (f : Cell m → Vertex m) (k : ℕ) :=
  ∀ e ∈ E, 2^(k+1) ≤ (fibre E f (f e)).card

def Next (E : Finset (Cell m)) (L R : Responses m) (a b : Cell m) :=
  ∃ e ∈ E, col R e = col R a ∧ row L e = row L b

structure Good (E : Finset (Cell m)) (L R : Responses m) (start : Vertex m)
    (l : ℕ) (p : ℕ → Cell m) : Prop where
  initial : row L (p 0) = start
  along : ∀ i ≤ l, p i ∈ E
  across : ∀ i < l, Next E L R (p i) (p (i+1))
  rows : LinearIndependent B (incs (fun i => (p i).1) l)
  cols : LinearIndependent B (incs (fun i => (p i).2) l)

variable {l : ℕ} {p : ℕ → Cell m}

def push (p : ℕ → Cell m) (l : ℕ) (a : Cell m) : ℕ → Cell m :=
  fun i => if i = l+1 then a else p i

lemma keep (a : Cell m) {i : ℕ} (h : i ≤ l) : push p l a i = p i :=
  if_neg (by omega)

lemma more (h : Good E L R start l p)
    (a b : Cell m) (ha : a ∈ E) (hb : b ∈ E)
    (ca : col R a = col R (p l)) (rb : row L b = row L a)
    (fx : a.1 - (p l).1 ∉ Submodule.span B (Set.range (incs (fun i => (p i).1) l)))
    (fy : b.2 - (p l).2 ∉ Submodule.span B (Set.range (incs (fun i => (p i).2) l))) :
    Good E L R start (l+1) (push p l b) := by
  have endpt : push p l b (l+1) = b := if_pos rfl
  refine ⟨?_,?_,?_,?_,?_⟩
  · rw [keep b (Nat.zero_le l), h.initial]
  · intro i hi
    rcases hi.eq_or_lt with rfl | ht
    · rwa [endpt]
    · rw [keep b (Nat.le_of_lt_succ ht)]
      exact h.along i (Nat.le_of_lt_succ ht)
  · intro i hi
    rw [keep b (Nat.le_of_lt_succ hi)]
    rcases (Nat.le_of_lt_succ hi).eq_or_lt with rfl | lt
    · rw [endpt]
      exact ⟨a,ha,ca,rb.symm⟩
    · rw [keep b (Nat.succ_le_of_lt lt)]
      exact h.across i lt
  · apply extendLI h.rows
    · exact fun i hi => congrArg Prod.fst (keep b hi)
    · rw [endpt, (Prod.mk.inj rb).1]
      exact fx
  · apply extendLI h.cols
    · exact fun i hi => congrArg Prod.snd (keep b hi)
    · rw [endpt]
      exact fy

set_option maxHeartbeats 500000 in
lemma fork (hl : l < k) (dL : Dense E (row L) k) (dR : Dense E (col R) k)
    (h : Good E L R start l p) :
    ∃ f : Fin (2^k) × Fin (2^k) → Cell m,
      Function.Injective f ∧ ∀ i, Good E L R start (l+1) (push p l (f i)) := by
  have ic : Set.InjOn (fun a : Cell m => a.1) ↑(fibre E (col R) (col R (p l))) := by
    intro a ha b hb eq
    have e := (mem_filter.mp ha).2.trans (mem_filter.mp hb).2.symm
    exact Prod.ext eq (Prod.mk.inj e).1
  obtain ⟨a,ia,ha⟩ := options hl _ (dR (p l) (h.along l le_rfl))
    Prod.fst ic (fun i => (p i).1)
  have moreChoices : ∀ i, ∃ b : Fin (2^k) → Cell m, Function.Injective b ∧
      ∀ j, b j ∈ fibre E (row L) (row L (a i)) ∧
        (b j).2 - (p l).2 ∉ Submodule.span B (Set.range (incs (fun i => (p i).2) l)) := by
    intro i
    have ir : Set.InjOn (fun a : Cell m => a.2) ↑(fibre E (row L) (row L (a i))) := by
      intro u hu v hv eq
      have e := (mem_filter.mp hu).2.trans (mem_filter.mp hv).2.symm
      exact Prod.ext (Prod.mk.inj e).1 eq
    exact options hl _ (dL (a i) (mem_filter.mp (ha i).1).1) Prod.snd ir (fun i => (p i).2)
  choose b ib hb using moreChoices
  refine ⟨fun ij => b ij.1 ij.2, ?_, ?_⟩
  · rintro ⟨i,j⟩ ⟨u,v⟩ (eq : b i j = b u v)
    have eqRow : row L (a i) = row L (a u) := by
      rw [← (mem_filter.mp (hb i j).1).2, ← (mem_filter.mp (hb u v).1).2, eq]
    have e : i = u := ia (ic (ha i).1 (ha u).1 (Prod.mk.inj eqRow).1)
    subst u
    exact Prod.ext rfl (ib i eq)
  · rintro ⟨i,j⟩
    obtain ⟨⟨ha',ca⟩,fx⟩ := And.intro (mem_filter.mp (ha i).1) (ha i).2
    obtain ⟨⟨hb',rb⟩,fy⟩ := And.intro (mem_filter.mp (hb i j).1) (hb i j).2
    exact more h (a i) (b i j) ha' hb' ca rb fx fy

#print axioms fork


/- From one fixed starting vertex, independent paths grow by at least
    2^k choices per edge until they have 2k+1 edges. -/
set_option maxHeartbeats 500000 in
lemma grow (dL : Dense E (row L) k) (dR : Dense E (col R) k)
    (e : Cell m) (he : e ∈ E) (l : ℕ) (lim : l ≤ k) :
    ∃ (P : Type) (_ : Fintype P) (s : P → ℕ → Cell m),
      Fintype.card P = (2^k)^(2*l+1) ∧ (∀ a, Good E L R (row L e) l (s a)) ∧
      (∀ a b, (∀ i ≤ l, s a i = s b i) → a = b) := by
  induction l with
  | zero =>
    obtain ⟨f,hf,h⟩ := sample ((Nat.pow_le_pow_right (by decide : 0 < 2)
      (Nat.le_succ k)).trans (dL _ he))
    refine ⟨Fin (2^k), inferInstance, fun i _ => f i, by simp, ?_, ?_⟩
    · intro a
      refine ⟨(mem_filter.mp (h a)).2,fun _ _ => (mem_filter.mp (h a)).1,?_,?_,?_⟩
      · intro i hi
        omega
      · exact linearIndependent_empty_type
      · exact linearIndependent_empty_type
    · exact fun a b eq => hf (eq 0 le_rfl)
  | succ l ih =>
    obtain ⟨P,inst,s,cnt,h,inj⟩ := ih (by omega)
    choose f fi hg using fun a => fork lim dL dR (h a)
    refine ⟨P × (Fin (2^k) × Fin (2^k)), inferInstance, fun a => push (s a.1) l (f a.1 a.2),
      ?_,fun a => hg a.1 a.2,?_⟩
    · simp only [Fintype.card_prod, cnt, Fintype.card_fin]
      rw [show 2*(l+1)+1 = (2*l+1)+2 by omega,pow_add _ (2*l+1) 2,pow_two]
    · rintro ⟨a,i⟩ ⟨b,j⟩ eq
      have e : a = b := by
        apply inj
        intro r hr
        simpa only [keep _ hr] using eq r (by omega)
      subst b
      have ef : f a i = f a j := by simpa only [push,if_true] using eq (l+1) le_rfl
      exact Prod.ext rfl (fi a ef)

#print axioms grow


variable {r : ℕ}

def Valid (E : Finset (Cell m)) (L R : Responses m) (U : Submodule B (Mat m m)) :=
  ∀ e ∈ E, outer e.1 e.2 - L e - R e ∈ U

set_option maxHeartbeats 600000 in
lemma sparse (U : Submodule B (Mat m m)) [Fintype U] (sizeU : Fintype.card U ≤ 2^r)
    (pos : 0 < k) (budget : 2*m + r ≤ k*k) (valid : Valid E L R U)
    (ne : E.Nonempty) (dL : Dense E (row L) k) (dR : Dense E (col R) k) : False := by
  classical
  obtain ⟨e,he⟩ := ne
  obtain ⟨P,inst,s,sz,h,inj⟩ := grow dL dR e he k le_rfl
  let x := fun a i => (s a i).1
  let y := fun a i => (s a i).2
  let V := E.image (col R)
  let last : P → ↥V := fun a => ⟨col R (s a k), mem_image_of_mem _ ((h a).along k le_rfl)⟩
  let center : ↥V → Mat m m := fun v => outer e.1 v.val.1 - L e - v.val.2
  let X := fun a => dx (x a) k
  let Y := fun a => dy (y a) k
  have res : ∀ a, X a * Y a - center (last a) ∈ U := by
    intro a
    have cross : ∀ i < k, outer (x a (i+1)) (y a i) - L (s a (i+1)) - R (s a i) ∈ U := by
      intro i hi
      obtain ⟨c,hc,h1,h2⟩ := (h a).across i hi
      obtain ⟨cx,cl⟩ := Prod.mk.inj h2
      obtain ⟨cy,cr⟩ := Prod.mk.inj h1
      have q := valid c hc
      rw [cx,cy,cl,cr] at q
      exact q
    have tel := telescope U (x a) (y a) (L ∘ s a) (R ∘ s a)
      (fun i hi => valid _ ((h a).along i hi)) cross
    obtain ⟨z,z'⟩ := Prod.mk.inj (h a).initial
    change x a 0 = e.1 at z
    simp only [Function.comp_apply, z, z'] at tel
    exact tel
  have left : ∀ a, ∃ D : Mat k m, D * X a = 1 := by
    intro a
    apply hasInverse
    exact (h a).rows
  have right : ∀ a, ∃ J : Mat m k, Y a * J = 1 := by
    intro a
    obtain ⟨D,hD⟩ := hasInverse (liDy (y := y a) (h a).cols)
    refine ⟨D.transpose, ?_⟩
    simpa only [Matrix.transpose_mul, Matrix.transpose_transpose,
      Matrix.transpose_one] using congrArg Matrix.transpose hD
  have unique : ∀ a b, last a = last b → X a = X b → Y a = Y b → a = b := by
    intro a b eq u v
    have hx : x a 0 = x b 0 :=
      (Prod.mk.inj ((h a).initial.trans (h b).initial.symm)).1
    have hy : y a k = y b k := congrArg (fun t : ↥V => t.val.1) eq
    have both := labels hx hy u v
    apply inj
    exact fun i hi => Prod.ext (both i hi).1 (both i hi).2
  have bound := count U last center X Y res left right unique
  have small : Fintype.card ↥V ≤ 2^(2*m) := by
    rw [Fintype.card_coe]
    apply card_image_le.trans
    apply (card_le_univ _).trans
    unfold Cell Word
    rw [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, ZMod.card, two_mul, pow_add]
  rw [sz] at bound
  exact not_le.mpr (gap pos budget) (bound.trans
    (Nat.mul_le_mul_right _ (Nat.mul_le_mul small sizeU)))

#print axioms sparse


/-- Main list bound. The functions L and R may each depend on the *entire* cell.
    Each distinct pair of own word and selected response is counted once. -/
theorem listBound (E : Finset (Cell m)) (L R : Responses m)
    (U : Submodule B (Mat m m)) [Fintype U] (sizeU : Fintype.card U ≤ 2^r)
    (pos : 0 < k) (budget : 2*m + r ≤ k*k) (valid : Valid E L R U) :
    E.card ≤ ((E.image (row L)).card + (E.image (col R)).card) * 2^(k+1) := by
  classical
  let vertices := (E.image (row L)).disjSum (E.image (col R))
  let inc : Vertex m ⊕ Vertex m → Cell m → Prop :=
    Sum.elim (fun v e => row L e = v) (fun v e => col R e = v)
  rw [← Finset.card_disjSum]
  apply prune vertices E inc
  intro t ht ne
  by_contra allHigh
  have ok : Valid t L R U := fun e he => valid e (ht he)
  refine sparse U sizeU pos budget ok ne ?_ ?_
  · intro e he
    by_contra low
    apply allHigh
    refine ⟨Sum.inl (row L e), inl_mem_disjSum.mpr (mem_image_of_mem _ (ht he)), ?_, ?_⟩
    · exact ⟨e,mem_filter.mpr ⟨he,rfl⟩⟩
    · have eq : t.filter (inc (Sum.inl (row L e))) = fibre t (row L) (row L e) := by
        ext b
        simp only [fibre,mem_filter]
        rfl
      rw [eq]
      exact (not_le.mp low).le
  · intro e he
    by_contra low
    apply allHigh
    refine ⟨Sum.inr (col R e), inr_mem_disjSum.mpr (mem_image_of_mem _ (ht he)), ?_, ?_⟩
    · exact ⟨e,mem_filter.mpr ⟨he,rfl⟩⟩
    · have eq : t.filter (inc (Sum.inr (col R e))) = fibre t (col R) (col R e) := by
        ext b
        simp only [fibre,mem_filter]
        rfl
      rw [eq]
      exact (not_le.mp low).le

#print axioms listBound

end MixedLists
