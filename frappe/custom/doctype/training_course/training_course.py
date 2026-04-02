# Copyright (c) 2026, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.website.website_generator import WebsiteGenerator

class TrainingCourse(WebsiteGenerator):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.model.document import Document
        from frappe.types import DF
        from lms.lms.doctype.batch_enrollment.batch_enrollment import BatchEnrollment
        from lms.lms.doctype.classroom_files.classroom_files import ClassroomFiles
        from lms.lms.doctype.lms_assessment.lms_assessment import LMSAssessment
        from lms.lms.doctype.lms_program_course.lms_program_course import LMSProgramCourse
        from lms.lms.doctype.modules_chapters.modules_chapters import ModulesChapters
        from lms.lms.doctype.training_course_attendance_details.training_course_attendance_details import TrainingCourseAttendanceDetails

        attendance_details: DF.Table[TrainingCourseAttendanceDetails]
        calendar_event_id: DF.Data | None
        class_days: DF.Data | None
        class_to: DF.Time | None
        classroom_code: DF.Data | None
        company: DF.Link | None
        course_description: DF.SmallText | None
        course_name: DF.Data
        course_sessions: DF.Table[Document]
        created_by: DF.Literal["", "Faculty", "Company"]
        duration: DF.Int
        end_date: DF.Date
        enrollment_code: DF.Data | None
        exam_end_date: DF.Datetime | None
        exam_start_date: DF.Datetime | None
        feed_back_1: DF.TextEditor | None
        feed_back_2: DF.TextEditor | None
        friday: DF.Check
        google_classroom_id: DF.Data | None
        google_classroom_link: DF.Data | None
        google_meet_link: DF.Data | None
        link_doej: DF.Link | None
        lms_df: DF.Table[LMSProgramCourse]
        lms_notes: DF.Table[ClassroomFiles]
        module_chapters: DF.Table[ModulesChapters]
        module_name: DF.Data | None
        monday: DF.Check
        month: DF.Literal["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
        notes: DF.TextEditor | None
        room: DF.Data | None
        saturday: DF.Check
        section: DF.Literal["", "Morning", "Evening", "Afternoon", "Night"]
        start_date: DF.Date
        start_time: DF.Time
        student_emails: DF.Table[Document]
        sunday: DF.Check
        sync_error: DF.Text | None
        sync_status: DF.Literal["Pending", "Synced", "Failed"]
        table_fciz: DF.Table[LMSAssessment]
        table_monf: DF.Table[BatchEnrollment]
        teacher_email: DF.Link
        teaching_mode: DF.Literal["", "Face to Face", "Blended", "E-learning"]
        thursday: DF.Check
        total_no_of_class: DF.Data | None
        tuesday: DF.Check
        wednesday: DF.Check
        year: DF.Literal["2000", "2001", "2002", "2003", "2004", "2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026", "2027", "2028", "2029", "2030", "2031", "2032", "2033", "2034", "2035", "2036", "2037", "2038", "2039", "2040", "2041", "2042", "2043", "2044", "2045", "2046", "2047", "2048", "2049", "2050", "2051", "2052", "2053", "2054", "2055", "2056", "2057", "2058", "2059", "2060", "2061", "2062", "2063", "2064", "2065", "2066", "2067", "2068", "2069", "2070", "2071", "2072", "2073", "2074", "2075", "2076", "2077", "2078", "2079", "2080", "2081", "2082", "2083", "2084", "2085", "2086", "2087", "2088", "2089", "2090", "2091", "2092", "2093", "2094", "2095", "2096", "2097", "2098", "2099", "2100"]
    # end: auto-generated types
    pass
